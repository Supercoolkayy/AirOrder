# AirOrder

[Try a booking](https://airorder.pages.dev/book) · [Watch the 1:39 demo](https://airorder.pages.dev/watch) · [Listen to the recorded campaign](https://airorder.pages.dev/)

Northline Coffee booked three 30-second radio ads. The first played in full. The second cut out after 12 seconds. The third slot was silent. **What should the station get paid?**

AirOrder gives the advertiser a recording and a receipt for each slot. A separate listener checks the station’s audio against the approved ad. The station earns the agreed price through Nervos Fiber when the full ad plays within its booked time.

## What happened to the 3 CKB budget?

Each slot cost 1 CKB. In this run, two local Fiber nodes settled one payment using development funds.

| Recording | What the listener heard | Decision | Paid |
| --- | --- | --- | ---: |
| [Airing 1](evidence/airing-1.wav) | All 30 seconds | Both nodes confirmed payment | 1 CKB |
| [Airing 2](evidence/airing-2.wav) | The first 12 seconds | A reviewer listened and cancelled the payment | 0 CKB |
| [Airing 3](evidence/airing-3.wav) | Silence throughout the window | AirOrder released the hold automatically | 0 CKB |

The advertiser kept **2 CKB**. Routing fees were zero. No funds remained on hold.

The payment worker stopped just after the station settled the first invoice. On restart it checked the same payment hash with both nodes. Replaying the evidence left the station’s balance unchanged.

[Original ad](media/northline-coffee.wav) · [Receipts CSV](evidence/receipts.csv) · [Channel balances and event log](evidence/evidence.json) · [Node audit](evidence/rechecked-payments.json)

## Try it in your browser

1. Open [Book an ad](https://airorder.pages.dev/book). Keep the sample and choose **Send to demo station**.
2. Play the station’s part with **Accept booking**. Switch back to the advertiser with **Approve demo budget**.
3. Choose **Run audio check**. Listen to the first airing, then choose **Review recording** for the shortened one. Select **Release hold**.
4. Open **View breakdown** to see the remaining budget. Choose **View Fiber receipts** and **Check Fiber evidence** to inspect the saved Northline run.

The website lets you try both roles without an account or wallet. It compares audio in your browser and simulates airtime and payments. Uploaded ads and practice bookings stay in that browser. Relay FM is the local demo station. The other directory entries are listed for reference.

[![AirOrder showing the Northline Coffee recording, three bookings and one payment](media/airorder.png)](https://airorder.pages.dev/)

## Run the demo from a clone

The practice app needs Python 3.11 and a browser. It uses the included recordings. No npm install, wallet or running Fiber nodes are required.

```sh
git clone https://github.com/Supercoolkayy/AirOrder.git
cd AirOrder
python demo.py
```

Open [127.0.0.1:8790](http://127.0.0.1:8790/) and press Ctrl+C in the terminal when finished. Use `python demo.py --port 8791` if the default port is busy.

- `python demo.py --check` compares the recorded audio hashes, three unique invoices, CSV, node audit and channel balances. This checks consistency of the saved files. It cannot query the original nodes or authenticate who supplied the stream.
- `python demo.py --build` creates a static site in `.runtime/judge.zip`. To include the chapter player, download the [narrated MP4](https://airorder.pages.dev/demo.mp4) and run `python demo.py --build --video path/to/demo.mp4`.

## Run a new Fiber payment

The [Windows setup guide](ops/FIBER.md) starts a local CKB chain, two Fiber nodes, an HTTP radio station and a separate listener. It includes a timed three-slot test, a worker restart and a listener outage test. Fresh runs generate their own invoices and recordings.

For the audio and ledger tests on any machine with Python 3.11, run the following in a virtual environment.

```sh
python -m pip install -r requirements.txt
python -m unittest discover -v
```

## How it works

- [Station and listener](audio_engine.py) — The station streams audio in real time. A separate process decodes it with FFmpeg, aligns the approved ad to the capture and compares 125 ms frames. A connected listener hearing silence and a [disconnected listener](evidence/fault-results.json) give different results. A gap requires review.
- [Booking ledger](store.py) — SQLite stores the accepted recording digest, times and price. Authorization reserves the cost of each slot against the advertiser’s cap.
- [Fiber worker](payments.py) — Each slot gets one hold invoice. The worker waits for the station and buyer to confirm the hold, checks the recording before settlement and reconciles the same invoice after a restart.
- [Browser practice](web/studio.js) — The default exercise uses the saved audio. A [Web Worker](web/listener.js) compares it with the ad. Custom uploads use locally generated test airings.

The verifier is trusted and the demo uses one listening point. It can report what reached that listener. It cannot measure the audience or prove that every listener heard the same stream. No commercial station is connected. Public testnet operation remains unverified and the app rejects mainnet.
