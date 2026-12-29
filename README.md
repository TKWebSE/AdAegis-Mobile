# AdAegis Mobile

AdAegis の Android・iOS版。広告関連の通信を端末でブロックすることを目指す開発プロジェクトです。

**現状：共通ルール候補・検証用コンパイラ試作。Android/iOSアプリ本体は未実装、未配布。**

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
