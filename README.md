# AdAegis Mobile

AdAegis の Android・iOS版。広告関連の通信を端末でブロックすることを目指す開発プロジェクトです。

**Android のオフライン判定試験まで実装。実際の広告通信の遮断とiOS版は未実装です。**

## Android 試用版の実画面

Android 15 エミュレーターで初期OFF、判定ON、例外と手動指定を併用した状態を撮影しました。

<img src="android-trial/home.webp" width="31%" alt="初期OFF"> <img src="android-trial/active.webp" width="31%" alt="模擬遮断2件"> <img src="android-trial/manual.webp" width="31%" alt="例外の許可と手動指定">

4つの架空ドメインを対象に、ビルド時に tools/rules.py の dns_decision で8通りの結果を計算します。画面のスイッチで結果を比較できます。再起動でOFFに戻ります。VPN起動・DNS問い合わせ・通信権限・ログ保存はありません。仮アイコンとJavaの試験画面は将来のKotlin版とは独立しています。

[生成時の検証記録](https://github.com/TKWebSE/AdAegis-Mobile/actions/runs/53105323185) では既存の8テスト、32判定、署名と固定契約、例外優先と再起動を確認しました。実機のVPN同意、競合・暗号化DNS・復旧は未検証です。

Linux、Python 3.10以上、JDK 17、Android SDK Platform 35・Build Tools 35.0.0、OpenSSL、zip を用意し、ANDROID_HOME を設定して `bash android-trial/build-trial.sh` を実行します。Android 8以上、試用ID `io.github.tkwebse.adaegis.trial`、0.1.0-trial（1）。署名は使い捨てで上書きできません。本人承認後の検証専用端末を想定します。正式証明書の比較値は合成値です。通常の試験CIに残すのは画面記録のみです。

## プラットフォーム

| 対象 | 方式 | 範囲・制約 |
|---|---|---|
| Android | Kotlin + VpnService による端末内DNSフィルタ（第一候補） | 本人のVPN許可が必要。既存VPNとの同時利用不可の場合あり。暗号化DNSや同一配信元広告をすべて遮断するものではない。 |
| iOS | SwiftUI + Safari Content Blocker / Safari Web Extension | Safariのコンテンツブロック。全アプリやChromeには適用されない。Xcode・署名・配布方式の確認が必要。 |

## 共通方針
- [AdAegis（PC向け）](https://github.com/TKWebSE/AdAegis) のルール・ブランドを再利用。端末内設定・ユーザーが停止できるON/OFFと許可リスト。
- 既存のブラウザやVPN設定を無断変更しない。ホスティング・ログイン・広告通信ログ・外部送信なし。通常のDNS名前解決に必要な通信以外、運用のための外部サービスは設けない。
- Androidで全通信を外部中継したりTLS傍受しない。正常な通信を壊さないこと、停止時の完全復旧、誤遮断回帰、IPv4/IPv6をテスト。
- iOSはPWAだけでは他アプリの通信を制御できないため、ネイティブ拡張を中心にする。

## 公式資料
- [Android VPN](https://developer.android.com/develop/connectivity/vpn)
- [Apple Content Blocker](https://developer.apple.com/documentation/SafariServices/creating-a-content-blocker)
- [Safari Web Extension](https://developer.apple.com/documentation/safariservices/blocking-content-with-your-safari-web-extension)
- [Chrome Web Store: モバイルの拡張機能非対応](https://support.google.com/chrome_webstore/answer/1698338)


## 共通ルールの開発
[共通ルールの実装準備](docs/shared-rules.md) を参照。Python基準実装と8件の単体試験を同梱。実VPN・Safari実機動作は未検証。
