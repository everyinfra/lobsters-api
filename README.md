# Lobsters API

[English](#english) · [中文](#中文)

## English

This repo reads public Lobsters data with Python or curl. You can read the front page, the newest stories and a tag's stories, plus a story's details, its comments, and a user's profile. You need one EveryInfra API key. You do not need a Lobsters account or cookie. The same API also works as an MCP tool in Claude and Cursor. Billing is per call: these 5 capabilities cost $0.79 per 1,000 calls (about $0.00079 per call). Failed calls and empty results are not charged. The EveryInfra Lobsters API has 6 capabilities, all listed on the platform page: <https://everyinfra.com/en/lobsters-api?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/lobsters-api.git
cd lobsters-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py hot --out hot.csv
python main.py tag rust --out tag.csv
python main.py story "<story url>" --out story.json
python main.py comments "<story url>" --out comments.csv
python main.py user jcs --out user.json
```

- For `story` and `comments`, pass a link like https://lobste.rs/s/<short_id>, or just the short_id; the `url` from a `hot` or `tag` row works.
- For `user`, pass a username (for example jcs) or https://lobste.rs/u/<username>.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- `--pages N` follows `next_page_token` for N pages. Each page counts as one call.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"lobsters","action":"trending","params":{}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `tag_posts`, `post_detail`, `comments`, and `profile` are in [examples/curl.sh](examples/curl.sh).

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=en_mcp>

### Price

| `action` | Per 1,000 calls |
|---|---|
| `trending` | $0.79 |
| `tag_posts` | $0.79 |
| `post_detail` | $0.79 |
| `comments` | $0.79 |
| `profile` | $0.79 |

- Billing is per call, about $0.00079 each. Failed calls, empty results, parameter errors, and authentication failures are not charged.
- Each page fetched with `--pages` counts as one call.
- A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=en_pricing>
- Prices for the 1 other Lobsters capability are on the platform page: <https://everyinfra.com/en/lobsters-api?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=en_pricing>

### Fields

These are the fields that the 5 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `trending` (trending)

| Field | Meaning |
|---|---|
| `id` | Short code of the story (such as 5kmyma) on story rows; on `comments`, the comment's short code. |
| `url` | Link on Lobsters: the story's discussion page, or on `profile` the user's profile page. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `upvote_count` | Net score, upvotes minus downvotes; the site does not show the two separately. |
| `comment_count` | Number of comments on the story. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `tags` | Array of tags. |
| `links` | The links submitted with the story. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `rank` | Position of the row in this response, from 1. |
| `collected_at` | When this data was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `text` | The story's own text, absent for stories that are only a link; on `comments`, the comment as plain text. |

All parameters and fields: <https://everyinfra.com/en/lobsters-api/trending?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=en_fields_trending>

#### `tag_posts` (tag posts)

| Field | Meaning |
|---|---|
| `id` | Short code of the story (such as 5kmyma) on story rows; on `comments`, the comment's short code. |
| `url` | Link on Lobsters: the story's discussion page, or on `profile` the user's profile page. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `upvote_count` | Net score, upvotes minus downvotes; the site does not show the two separately. |
| `comment_count` | Number of comments on the story. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `tags` | Array of tags. |
| `links` | The links submitted with the story. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `rank` | Position of the row in this response, from 1. |
| `collected_at` | When this data was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/lobsters-api/tag_posts?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=en_fields_tag_posts>

#### `post_detail` (post details)

| Field | Meaning |
|---|---|
| `id` | Short code of the story (such as 5kmyma) on story rows; on `comments`, the comment's short code. |
| `url` | Link on Lobsters: the story's discussion page, or on `profile` the user's profile page. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `upvote_count` | Net score, upvotes minus downvotes; the site does not show the two separately. |
| `comment_count` | Number of comments on the story. |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `tags` | Array of tags. |
| `links` | The links submitted with the story. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `collected_at` | When this data was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/lobsters-api/post_detail?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=en_fields_post_detail>

#### `comments` (comments)

| Field | Meaning |
|---|---|
| `id` | Short code of the story (such as 5kmyma) on story rows; on `comments`, the comment's short code. |
| `post_id` | Short code of the story the comment belongs to. |
| `text` | The story's own text, absent for stories that are only a link; on `comments`, the comment as plain text. |
| `text_html` | The comment as HTML, with its formatting. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `upvote_count` | Net score, upvotes minus downvotes; the site does not show the two separately. |
| `depth` | Nesting level of the comment as the page gives it; `parent_id` tells which comment it replies to. |
| `rank` | Position of the row in this response, from 1. |
| `post_comment_count` | Number of comments on the story, repeated on every comment row. |
| `collected_at` | When this data was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `parent_id` | Short code of the comment being replied to; present only on replies to another comment. |

All parameters and fields: <https://everyinfra.com/en/lobsters-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=en_fields_comments>

#### `profile` (profile or object details)

| Field | Meaning |
|---|---|
| `username` | Username (@handle). |
| `url` | Link on Lobsters: the story's discussion page, or on `profile` the user's profile page. |
| `display_name` | Display name; can differ from username. |
| `avatar_url` | Avatar image link. |
| `collected_at` | When this data was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/lobsters-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=en_fields_profile>

### FAQ

**Do I need a Lobsters account or cookie to call the API?**

No. Send the `Authorization: Bearer` header with your API key. The request body holds `platform`, `action`, and the capability parameters. You do not scan a QR code, keep a login session, or open a browser.

**How much does it cost? Are failed calls charged? Is there a free allowance?**

Billing is per call, from $0.79 per 1,000 calls. Failed calls, empty results, parameter errors, and authentication failures are not charged. A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=en_faq>

**Can I connect the Lobsters API to Claude or Cursor?**

Yes. The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. You install no local program. Setup for Claude, Cursor, ChatGPT, and Claude Code: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=en_faq>.

**What legal points apply when I use Lobsters data?**

The EveryInfra Terms of Service require you to make sure your use of the data follows applicable law and the terms of the relevant platform. Do not use the data for anything illegal or anything that violates privacy or intellectual property rights. Do not use bulk scraping for harassment, fraud, or other abuse. When you use personal information such as nicknames and avatars, keep only the fields your business needs.

**Which Lobsters data can I get?**

The EveryInfra Lobsters API has 6 capabilities:

- trending
- latest posts
- tag posts
- post details
- comments
- profile or object details

Parameters and return fields for each capability are on the platform page: <https://everyinfra.com/en/lobsters-api?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=en_faq>

### Tested

Before release, we ran the 5 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py hot --out hot.csv` | 2026-12-06 01:26 | 25 | $0.000792 |
| `python main.py tag rust --out tag.csv` | 2026-12-06 01:26 | 25 | $0.000792 |
| `python main.py story "<story url>" --out story.json` | 2026-12-06 01:26 | 1 | $0.000792 |
| `python main.py comments "<story url>" --out comments.csv` | 2026-12-06 01:26 | 110 | $0.000792 |
| `python main.py user jcs --out user.json` | 2026-12-06 01:26 | 1 | $0.000792 |

## 中文

本仓库用 Python 或 curl 读 Lobsters 公开数据：读首页热门、最新帖子和标签下的帖子，帖子详情、评论和用户资料。只需一把 EveryInfra API Key，不用 Lobsters 账号和 Cookie，也能作为 MCP 工具接进 Claude、Cursor。按调用次数计费，这 5 个能力每千次 $0.79（每次约 $0.00079），失败和空结果不收费。Lobsters 共 6 个能力：<https://everyinfra.com/lobsters-api?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/lobsters-api.git
cd lobsters-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py hot --out hot.csv
python main.py tag rust --out tag.csv
python main.py story "<帖子链接>" --out story.json
python main.py comments "<帖子链接>" --out comments.csv
python main.py user jcs --out user.json
```

- `story` 和 `comments` 传 https://lobste.rs/s/<short_id> 形式的链接，也可以只传 short_id；可用 `hot`、`tag` 结果里的 `url`。
- `user` 传用户名（如 jcs）或 https://lobste.rs/u/<用户名>。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- `--pages N` 按 `next_page_token` 翻页，每翻一页算一次调用。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"lobsters","action":"trending","params":{}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`tag_posts`、`post_detail`、`comments`、`profile` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=zh_mcp>

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 首页热门 | `trending` | $0.79 |
| 标签下的帖子 | `tag_posts` | $0.79 |
| 内容详情 | `post_detail` | $0.79 |
| 评论 | `comments` | $0.79 |
| 主页或对象详情 | `profile` | $0.79 |

- 按调用次数计费，每次约 $0.00079；失败、空结果、参数错误和鉴权失败都不收费。
- `--pages` 翻的每一页算一次调用。
- 新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=zh_pricing>
- Lobsters 其他 1 个能力的单价见平台页 <https://everyinfra.com/lobsters-api?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=zh_pricing>

### 返回字段

下面是这 5 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `trending`（首页热门）

| 字段 | 含义 |
|---|---|
| `id` | 编号：story 的 short_id（如 5kmyma，trending、latest_posts、tag_posts、post_detail），或评论的 short_id（comments）。 |
| `url` | Lobsters 上的链接：story 的讨论页（trending、latest_posts、tag_posts、post_detail），或用户主页（profile）。 |
| `title` | 标题。 |
| `upvote_count` | 净得分：赞减踩（story 和评论都有）；平台不分开给赞和踩。 |
| `comment_count` | story 的评论数（trending、latest_posts、tag_posts、post_detail）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `tags` | 标签数组。 |
| `links` | story 提交的外部链接列表（trending、latest_posts、tag_posts、post_detail）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `rank` | 这一行在这一次结果里的位置，从 1 开始（trending、latest_posts、tag_posts、comments）。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `text` | 正文：story 自带的文字（没有自带文字的链接 story 没有这个字段），或评论的纯文本（comments）。 |

完整参数和字段：<https://everyinfra.com/lobsters-api/trending?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=zh_fields_trending>

#### `tag_posts`（标签下的帖子）

| 字段 | 含义 |
|---|---|
| `id` | 编号：story 的 short_id（如 5kmyma，trending、latest_posts、tag_posts、post_detail），或评论的 short_id（comments）。 |
| `url` | Lobsters 上的链接：story 的讨论页（trending、latest_posts、tag_posts、post_detail），或用户主页（profile）。 |
| `title` | 标题。 |
| `upvote_count` | 净得分：赞减踩（story 和评论都有）；平台不分开给赞和踩。 |
| `comment_count` | story 的评论数（trending、latest_posts、tag_posts、post_detail）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `tags` | 标签数组。 |
| `links` | story 提交的外部链接列表（trending、latest_posts、tag_posts、post_detail）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `rank` | 这一行在这一次结果里的位置，从 1 开始（trending、latest_posts、tag_posts、comments）。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/lobsters-api/tag_posts?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=zh_fields_tag_posts>

#### `post_detail`（内容详情）

| 字段 | 含义 |
|---|---|
| `id` | 编号：story 的 short_id（如 5kmyma，trending、latest_posts、tag_posts、post_detail），或评论的 short_id（comments）。 |
| `url` | Lobsters 上的链接：story 的讨论页（trending、latest_posts、tag_posts、post_detail），或用户主页（profile）。 |
| `title` | 标题。 |
| `upvote_count` | 净得分：赞减踩（story 和评论都有）；平台不分开给赞和踩。 |
| `comment_count` | story 的评论数（trending、latest_posts、tag_posts、post_detail）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `tags` | 标签数组。 |
| `links` | story 提交的外部链接列表（trending、latest_posts、tag_posts、post_detail）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/lobsters-api/post_detail?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=zh_fields_post_detail>

#### `comments`（评论）

| 字段 | 含义 |
|---|---|
| `id` | 编号：story 的 short_id（如 5kmyma，trending、latest_posts、tag_posts、post_detail），或评论的 short_id（comments）。 |
| `post_id` | 评论所在 story 的 short_id（comments）。 |
| `text` | 正文：story 自带的文字（没有自带文字的链接 story 没有这个字段），或评论的纯文本（comments）。 |
| `text_html` | 评论带格式的 HTML 原文（comments）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `upvote_count` | 净得分：赞减踩（story 和评论都有）；平台不分开给赞和踩。 |
| `depth` | 评论的嵌套层级（comments），照页面给的数；谁回复谁以 parent_id 为准。 |
| `rank` | 这一行在这一次结果里的位置，从 1 开始（trending、latest_posts、tag_posts、comments）。 |
| `post_comment_count` | 这个 story 的评论数（comments），来自这一次的汇总。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `parent_id` | 被回复的那条评论的 short_id（comments），回复别的评论时才有。 |

完整参数和字段：<https://everyinfra.com/lobsters-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=zh_fields_comments>

#### `profile`（主页或对象详情）

| 字段 | 含义 |
|---|---|
| `username` | 用户名（@handle）。 |
| `url` | Lobsters 上的链接：story 的讨论页（trending、latest_posts、tag_posts、post_detail），或用户主页（profile）。 |
| `display_name` | 显示名，可能与 username 不同。 |
| `avatar_url` | 头像图片链接。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/lobsters-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=zh_fields_profile>

### 常见问题

**调用时要不要提供 Lobsters 账号或 Cookie？**

不用，请求头带 `Authorization: Bearer` 和 API Key 就能调，请求体写 `platform`、`action` 和能力参数。不用扫码、维护登录状态，也不用开浏览器。

**怎么收费？失败了收不收钱？有免费额度吗？**

按调用次数计费，每千次 $0.79 起。失败、空结果、参数错误和鉴权失败都不收费。新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见定价页 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=zh_faq>

**能把 Lobsters 接口接进 Claude、Cursor 吗？**

能，远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key，不用装本地程序。Claude、Cursor、ChatGPT、Claude Code 配置见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=zh_faq>。

**用 Lobsters 数据要注意哪些合规问题？**

EveryInfra 服务条款要求你自行确保数据用法符合适用法律和相关平台条款，禁止用于违法、侵犯隐私或知识产权，或批量抓取用于骚扰、欺诈等恶意用途。用到昵称、头像等个人信息时，只留业务用得上的字段。

**可以拿到 Lobsters 的哪些数据？**

Lobsters 有 6 个能力：首页热门、最新帖子、标签下的帖子、内容详情、评论、主页或对象详情。每个能力的参数和返回字段见平台页 <https://everyinfra.com/lobsters-api?utm_source=github&utm_medium=example_repo&utm_campaign=lobsters-api&utm_content=zh_faq>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 5 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py hot --out hot.csv` | 2026-12-06 01:26 | 25 | $0.000792 |
| `python main.py tag rust --out tag.csv` | 2026-12-06 01:26 | 25 | $0.000792 |
| `python main.py story "<帖子链接>" --out story.json` | 2026-12-06 01:26 | 1 | $0.000792 |
| `python main.py comments "<帖子链接>" --out comments.csv` | 2026-12-06 01:26 | 110 | $0.000792 |
| `python main.py user jcs --out user.json` | 2026-12-06 01:26 | 1 | $0.000792 |

`post_detail` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "hfgpx2",
  "title": "Rex is now available to everyone",
  "upvote_count": 93,
  "comment_count": 110,
  "tags": [
    "release"
  ],
  "posted_at": "2026-12-03T18:37:43+00:00"
}
```

## Updates

One data API test like the ones above, every day on Telegram: [t.me/everyinfra](https://t.me/everyinfra)

每天一条数据接口实测，发在 Telegram 频道：[t.me/everyinfra](https://t.me/everyinfra)

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com)
<!-- /company-info -->

## License

MIT
