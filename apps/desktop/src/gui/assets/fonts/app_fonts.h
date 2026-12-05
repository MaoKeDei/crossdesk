#ifndef _APP_FONTS_H_
#define _APP_FONTS_H_

#include <cstdio>

#include <slint.h>

// Definitions live in gui_application.cpp; including the font headers in more
// than one translation unit would emit duplicate arrays.
// Font Awesome icon face.
extern unsigned char fa_solid_900_ttf[];
extern unsigned int fa_solid_900_ttf_len;

// HarmonyOS Sans SC (SC subset, GB2312 + Latin). Huawei publishes the family
// for free commercial use and embedding; the static instances below are cut
// from the variable font (wght 40..900) at 400 and 700.
extern unsigned char harmonyos_sans_sc_regular_ttf[];
extern unsigned int harmonyos_sans_sc_regular_ttf_len;
extern unsigned char harmonyos_sans_sc_bold_ttf[];
extern unsigned int harmonyos_sans_sc_bold_ttf_len;

// Slint only knows the fonts registered on a given window handle, so every
// window that shows text has to register the same set once.
inline void RegisterAppFonts(slint::Window& window) {
  struct Face {
    const char* name;
    unsigned char* data;
    unsigned int length;
  };
  const Face faces[] = {
      {"Font Awesome", fa_solid_900_ttf, fa_solid_900_ttf_len},
      {"HarmonyOS Sans SC Regular", harmonyos_sans_sc_regular_ttf,
       harmonyos_sans_sc_regular_ttf_len},
      {"HarmonyOS Sans SC Bold", harmonyos_sans_sc_bold_ttf,
       harmonyos_sans_sc_bold_ttf_len},
  };
  for (const Face& face : faces) {
    if (const auto error =
            window.window_handle().register_font_from_data(face.data,
                                                           face.length)) {
      // A missing text face is not fatal: Slint falls back to the system
      // family, so log it instead of aborting the window.
      std::fprintf(stderr, "Failed to register %s for Slint window: %s\n",
                   face.name, error->data());
    }
  }
}

#endif
