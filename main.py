import time
import logging
import lvgl as lv
from mpos import Activity, DisplayMetrics

logger = logging.getLogger(__name__)


class QuasiClock(Activity):
    refresh_timer = None

    def onCreate(self):
        self.screen = lv.obj()
        self.screen.set_scrollbar_mode(lv.SCROLLBAR_MODE.OFF)
        self.screen.remove_flag(lv.obj.FLAG.SCROLLABLE)
        self.screen.set_style_bg_color(lv.color_hex(0x1a1a2e), 0)
        self.screen.set_size(DisplayMetrics.width(), DisplayMetrics.height())

        w = DisplayMetrics.width()
        h = DisplayMetrics.height()

        card_gap = 4
        colon_gap = 2
        card_h = int(h * 0.35)

        card_w = 40
        colon_w = 8
        num_items = 8
        total_width = (card_w * 6) + (colon_w * 2) + (card_gap * 5) + (colon_gap * 4)
        start_x = (w - total_width) // 2
        start_y = (h - card_h) // 2 - 10

        card_bg_style = lv.style_t()
        card_bg_style.init()
        card_bg_style.set_bg_color(lv.color_hex(0xffffff))
        card_bg_style.set_bg_opa(lv.OPA.COVER)
        card_bg_style.set_radius(4)
        # card_bg_style.remove_flag(lv.obj.FLAG.SCROLLABLE)

        split_line_style = lv.style_t()
        split_line_style.init()
        split_line_style.set_bg_color(lv.color_hex(0x000000))
        split_line_style.set_bg_opa(lv.OPA.COVER)

        def create_digit_pair(x, y, w, h):
            top_bg = lv.obj(self.screen)
            top_bg.add_style(card_bg_style, 0)
            top_bg.set_size(w, h // 2 - 2)
            top_bg.set_pos(x, y)
            top_bg.remove_flag(lv.obj.FLAG.SCROLLABLE)

            # split_line = lv.obj(self.screen)
            # split_line.add_style(split_line_style, 0)
            # split_line.set_size(w, 4)
            # split_line.set_pos(x, y + h // 2 - 2)
            # split_line.remove_flag(lv.obj.FLAG.SCROLLABLE)

            bottom_bg = lv.obj(self.screen)
            bottom_bg.add_style(card_bg_style, 0)
            bottom_bg.set_size(w, h // 2 - 2)
            bottom_bg.set_pos(x, y + h // 2 + 2)
            bottom_bg.remove_flag(lv.obj.FLAG.SCROLLABLE)

            label_top = lv.label(top_bg)
            label_top.set_text("")
            label_top.set_style_text_font(lv.font_montserrat_28, 0)
            label_top.set_style_text_color(lv.color_hex(0x000000), 0)
            label_top.set_style_text_align(lv.TEXT_ALIGN.CENTER, 0)
            
            # label_top.set_style_text_align(lv.TEXT_ALIGN.TOP, 0)
            # label_top.set_size(w, h // 2 - 2)
            label_top.set_size(w,h)
            label_top.center()
            label_top.set_pos(0,h//2)
            label_top.remove_flag(lv.obj.FLAG.SCROLLABLE)

            label_bottom = lv.label(bottom_bg)
            label_bottom.set_text("")
            label_bottom.set_style_text_font(lv.font_montserrat_28, 0)
            label_bottom.set_style_text_color(lv.color_hex(0x666666), 0)
            label_bottom.set_style_text_align(lv.TEXT_ALIGN.CENTER, 0)
            # label_bottom.set_size(w, h // 2 - 2)
            label_bottom.set_size(w, h)
            label_bottom.center()
            # label_bottom.set_pos(0,card_h)
            # label_bottom.set_pos(0, 8)
            label_bottom.set_pos(0, card_h//16)
            label_bottom.remove_flag(lv.obj.FLAG.SCROLLABLE)

            return label_top, label_bottom

        def create_colon(x, y, w, h):
            colon_bg = lv.obj(self.screen)
            colon_bg.add_style(card_bg_style, 0)
            colon_bg.set_size(w, h)
            colon_bg.set_pos(x, y)
            colon_bg.remove_flag(lv.obj.FLAG.SCROLLABLE)

            label = lv.label(colon_bg)
            label.set_text("")
            label.set_style_text_font(lv.font_montserrat_28, 0)
            label.set_style_text_color(lv.color_hex(0x000000), 0)
            label.set_style_text_align(lv.TEXT_ALIGN.CENTER, 0)
            label.set_size(w, h)
            label.center()
            return label

        x = start_x

        self.hour_tens_top, self.hour_tens_bottom = create_digit_pair(x, start_y, card_w, card_h)
        x += card_w + card_gap

        self.hour_units_top, self.hour_units_bottom = create_digit_pair(x, start_y, card_w, card_h)
        x += card_w + card_gap

        # self.colon1 = create_colon(x, start_y, colon_w, card_h)
        x += colon_w + colon_gap

        self.min_tens_top, self.min_tens_bottom = create_digit_pair(x, start_y, card_w, card_h)
        x += card_w + card_gap

        self.min_units_top, self.min_units_bottom = create_digit_pair(x, start_y, card_w, card_h)
        x += card_w + card_gap

        # self.colon2 = create_colon(x, start_y, colon_w, card_h)
        x += colon_w + colon_gap

        self.sec_tens_top, self.sec_tens_bottom = create_digit_pair(x, start_y, card_w, card_h)
        x += card_w + card_gap

        self.sec_units_top, self.sec_units_bottom = create_digit_pair(x, start_y, card_w, card_h)

        date_bg = lv.obj(self.screen)
        date_bg.set_size(w, 28)
        date_bg.set_pos(0, h - 28)
        date_bg_style = lv.style_t()
        date_bg_style.init()
        date_bg_style.set_bg_color(lv.color_hex(0x2d2d44))
        date_bg_style.set_bg_opa(lv.OPA.COVER)
        date_bg.add_style(date_bg_style, 0)
        date_bg.remove_flag(lv.obj.FLAG.SCROLLABLE)

        self.date_lbl = lv.label(date_bg)
        self.date_lbl.set_text("")
        self.date_lbl.set_style_text_font(lv.font_montserrat_14, 0)
        self.date_lbl.set_style_text_color(lv.color_hex(0x8b8b9e), 0)
        self.date_lbl.set_size(w, 28)
        self.date_lbl.center()
        self.date_lbl.remove_flag(lv.obj.FLAG.SCROLLABLE)


        self.setContentView(self.screen)

    def update_time(self, timer):
        now = time.localtime()
        hour = now[3]
        minute = now[4]
        second = now[5]

        hour_tens = hour // 10
        hour_units = hour % 10
        min_tens = minute // 10
        min_units = minute % 10
        sec_tens = second // 10
        sec_units = second % 10

        self.hour_tens_top.set_text("%d" % hour_tens)
        self.hour_tens_bottom.set_text("%d" % hour_tens)
        self.hour_units_top.set_text("%d" % hour_units)
        self.hour_units_bottom.set_text("%d" % hour_units)
        # self.colon1.set_text(":")
        self.min_tens_top.set_text("%d" % min_tens)
        self.min_tens_bottom.set_text("%d" % min_tens)
        self.min_units_top.set_text("%d" % min_units)
        self.min_units_bottom.set_text("%d" % min_units)
        # self.colon2.set_text(":")
        self.sec_tens_top.set_text("%d" % sec_tens)
        self.sec_tens_bottom.set_text("%d" % sec_tens)
        self.sec_units_top.set_text("%d" % sec_units)
        self.sec_units_bottom.set_text("%d" % sec_units)

        year, month, day = now[0], now[1], now[2]
        weekdays = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        weekday = weekdays[now[6]]
        self.date_lbl.set_text("%s %02d-%02d-%02d" % (weekday, year, month, day))

    def onResume(self, screen):
        super().onResume(screen)
        if __debug__:
            logger.debug("QuasiClock onResume")

        def update(timer):
            self.update_time(timer)

        self.update_time(None)
        self.refresh_timer = lv.timer_create(update, 200, None)

    def onPause(self, screen):
        super().onPause(screen)
        if self.refresh_timer:
            self.refresh_timer.delete()
            self.refresh_timer = None
        if __debug__:
            logger.debug("QuasiClock onPause")
