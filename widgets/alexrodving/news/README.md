# news

Headlines from Russian RSS feeds: a tile with the latest titles and a full-screen
list with feed switching.

**Feeds:** Habr, Lenta.ru, TASS, RIA Novosti, Kommersant. The tile shows as many
headlines as fit its height; tapping it opens the full list, where the feed can be
switched and a headline opens the article in the browser. Pull down to refresh.

**What the tile shows:** a coloured feed name, the headlines, and under each of
them the feed's own colour and how long ago it was published. The "all" tab mixes
every feed, newest first, and names the feed each headline came from; inside a
feed the line shows the author or the rubric instead. Each feed has its own
colour, so the news of one source is told apart at a glance.

**Packages:** `python` (the widget's command parses the feeds with Python's
standard library and reads them at the same time, so a slow feed does not hold up
the others).

---

Новости из русских RSS: плитка с заголовками и полноскранный список с
переключением источника.

**Ленты:** Хабр, Лента.ру, ТАСС, РИА Новости, Коммерсант. Плитка показывает столько
заголовков, сколько в неё помещается; тап открывает полный список, где можно
переключить ленту, а тап по заголовку открывает статью в браузере. Потяните вниз,
чтобы обновить.

**Что на плитке:** название ленты цветом, заголовки, а под каждым — цвет ленты и
время публикации. Вкладка «все» смешивает все ленты, свежие сверху, и называет
ленту, из которой взят каждый заголовок; внутри ленты вместо ленты стоит автор
или рубрика. У каждой ленты свой цвет, поэтому новости одного источника видно
сразу.

**Пакеты:** `python` (команда виджета разбирает ленты стандартной библиотекой
Python и читает их одновременно, так что медленная лента не задерживает
остальные).
