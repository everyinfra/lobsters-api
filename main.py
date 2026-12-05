"""Lobsters API 示例（Lobsters API in Python）。

  python main.py hot --out hot.csv                        # 首页热门 / front page
  python main.py tag rust --out tag.csv                   # 标签帖子 / tag
  python main.py story "<帖子链接>" --out story.json      # 帖子详情 / story
  python main.py comments "<帖子链接>" --out comments.csv # 评论 / comments
  python main.py user jcs --out user.json                 # 用户资料 / user
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    h = sub.add_parser("hot", help="首页热门 / front page")
    t = sub.add_parser("tag", help="标签下的帖子 / a tag's stories")
    t.add_argument("tag")
    s = sub.add_parser("story", help="帖子详情 / one story")
    s.add_argument("url")
    c = sub.add_parser("comments", help="帖子评论 / comments")
    c.add_argument("url")
    u = sub.add_parser("user", help="用户资料 / a user")
    u.add_argument("username")
    for x in (h, t):
        x.add_argument("--pages", type=int, default=1, help="最多翻几页，每页算一次调用 / max pages, one call each")
    for x in (h, t, s, c, u):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "hot":
        rows, charged = fetch("trending", {}, a.pages)
    elif a.cmd == "tag":
        rows, charged = fetch("tag_posts", {"tag": a.tag}, a.pages)
    elif a.cmd == "story":
        rows, charged = fetch("post_detail", {"url": a.url})
    elif a.cmd == "comments":
        rows, charged = fetch("comments", {"url": a.url})
    else:
        rows, charged = fetch("profile", {"username": a.username})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
