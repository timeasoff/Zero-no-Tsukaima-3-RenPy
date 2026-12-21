
## Main Menu screen ############################################################
##
## Used to display the main menu when Ren'Py starts.
##
## https://www.renpy.org/doc/html/screen_special.html#main-menu

screen main_menu():
    tag menu

    add gui.main_menu_background:
        xalign 0.5
        yalign 0.5
        fit "cover"

    frame:
        style "main_menu_frame"

    if renpy.variant("touch"):
        add touch_menu_border_strip pos (490, 0) xysize (42, 1080)
    else:
        add menu_border_strip pos (448, 0) xysize (42, 1080)

    use navigation

style main_menu_frame is empty
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_version is main_menu_text

style main_menu_frame:
    xsize 468
    yfill True

    background menu_paper

style main_menu_vbox:
    xalign 1.0
    xoffset -30
    xmaximum 1200
    yalign 1.0
    yoffset -30

style main_menu_text:
    properties gui.text_properties("main_menu", accent=True)

style main_menu_title:
    properties gui.text_properties("title")

style main_menu_version:
    properties gui.text_properties("version")

