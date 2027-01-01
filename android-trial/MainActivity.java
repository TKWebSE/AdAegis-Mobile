package io.github.tkwebse.adaegis.trial;

import android.app.Activity;
import android.os.Bundle;
import android.graphics.drawable.GradientDrawable;
import android.view.Gravity;
import android.widget.*;
import java.io.*;
import java.nio.charset.StandardCharsets;

public final class MainActivity extends Activity {
    private static final int TEXT = 0xffedf6ff, MUTED = 0xffb6cae3, MINT = 0xff70e9dd, AMBER = 0xffffba76;
    private final TextView[] rows = new TextView[4];
    private final String[][] decisions = new String[8][];
    private LinearLayout body;
    private Switch enabled, exception, manual;
    private TextView summary;

    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        ScrollView scroll = new ScrollView(this);
        scroll.setBackground(new GradientDrawable(GradientDrawable.Orientation.TL_BR,
                new int[]{0xff14334b, 0xff091426, 0xff181b37}));
        scroll.setOnApplyWindowInsetsListener((v, i) -> {
            v.setPadding(i.getSystemWindowInsetLeft(), i.getSystemWindowInsetTop(),
                    i.getSystemWindowInsetRight(), i.getSystemWindowInsetBottom());
            return i;
        });
        body = new LinearLayout(this);
        body.setOrientation(LinearLayout.VERTICAL);
        body.setPadding(dp(18), dp(16), dp(18), dp(24));
        scroll.addView(body);
        setContentView(scroll);
        text("AdAegis    /    OFFLINE LAB", 16, MINT);
        text("ルール判定を試す", 26, TEXT);
        text("架空の4件だけで試します。VPNは起動せず、端末の通信も変わりません。", 15, MUTED);
        try (BufferedReader in = new BufferedReader(new InputStreamReader(
                getAssets().open("decisions.tsv"), StandardCharsets.US_ASCII))) {
            for (int i=0; i<8; i++) {
                decisions[i] = in.readLine().split("\\t");
                if (decisions[i].length != 4) throw new IOException();
            }
        } catch (IOException | NullPointerException e) {
            text("教材を読み込めません", 16, AMBER);
            return;
        }
        enabled = toggle("模擬判定を有効にする");
        text("基本ルール　ads.example とその配下", 14, MUTED);
        exception = toggle("例外許可　safe.ads.example");
        manual = toggle("手動指定　video.example");
        summary = text("", 20, TEXT);
        for (int i=0; i<rows.length; i++) {
            rows[i] = text("", 16, MINT);
            panel(rows[i]);
        }
        text("例外許可が優先されます。notads.example は別のドメインです。再起動で設定をリセットします。", 14, MUTED);
        update();
    }

    private int dp(int n) { return Math.round(n * getResources().getDisplayMetrics().density); }

    private void panel(TextView v) {
        GradientDrawable bg = new GradientDrawable();
        bg.setColor(0xff1b3049);
        bg.setCornerRadius(dp(13));
        v.setBackground(bg);
        v.setGravity(Gravity.CENTER_VERTICAL);
        v.setMinHeight(dp(50));
        v.setPadding(dp(12), dp(6), dp(12), dp(6));
        LinearLayout.LayoutParams p = new LinearLayout.LayoutParams(-1, -2);
        p.setMargins(0, dp(6), 0, dp(2));
        v.setLayoutParams(p);
    }

    private TextView text(String value, int size, int color) {
        TextView v = new TextView(this);
        v.setText(value);
        v.setTextSize(size);
        v.setTextColor(color);
        v.setPadding(dp(3), dp(6), dp(3), dp(6));
        body.addView(v, -1, -2);
        return v;
    }

    private Switch toggle(String label) {
        Switch v = new Switch(this);
        v.setText(label);
        v.setTextSize(15);
        v.setTextColor(TEXT);
        v.setSaveEnabled(false);
        panel(v);
        body.addView(v);
        v.setOnCheckedChangeListener((button, checked) -> update());
        return v;
    }

    private void update() {
        int index = (enabled.isChecked() ? 4 : 0) + (exception.isChecked() ? 2 : 0)
                + (manual.isChecked() ? 1 : 0);
        String[] names = {"img.ads.example", "safe.ads.example", "notads.example", "video.example"};
        int count = 0;
        for (int i=0; i<rows.length; i++) {
            boolean blocked = "block".equals(decisions[index][i]);
            if (blocked) count++;
            rows[i].setText((blocked ? "遮断  " : "許可  ") + names[i]);
            rows[i].setTextColor(blocked ? AMBER : MINT);
        }
        summary.setText(enabled.isChecked() ? "模擬遮断 " + count + " / 4" : "模擬判定 OFF");
    }
}
