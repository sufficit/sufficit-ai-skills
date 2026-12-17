# Accounts, contexts, login, users and API keys

[Authentication and accounts](auth.md) · [Operations](auth.md#operations) · [QuePasa API](../../SKILL.md#complete-api-reference)

QuePasa 5.26.1125.1212, canonical API v5.

The field names below use their wire casing. An explicit null is separate from an omitted property.

- [`APIKey`](#apikey) · [`Account`](#account) · [`AccountUser`](#accountuser)
- [`AuthSession`](#authsession) · [`AuthUser`](#authuser) · [`Branding`](#branding)
- [`Claim`](#claim) · [`ContextGrant`](#contextgrant) · [`ContextItem`](#contextitem)
- [`ContextItems`](#contextitems) · [`ContextSessionItems`](#contextsessionitems) · [`DisconnectStats`](#disconnectstats)
- [`ListedUser`](#listeduser) · [`LoginConfig`](#loginconfig) · [`LoginResult`](#loginresult)
- [`LoginUser`](#loginuser) · [`OAuthExchange`](#oauthexchange) · [`OAuthLogin`](#oauthlogin)
- [`User`](#user) · [`UserRole`](#userrole) · [`Users`](#users)

## APIKey

| Field | Type | Presence |
| --- | --- | --- |
| `apikey` | string | Required |
| `header` | string | Required |
| `warning` | string | Required |

## Account

| Field | Type | Presence |
| --- | --- | --- |
| `user` | `AccountUser` | Required |
| `serverCount` | integer | Required |
| `version` | string | Required |
| `relaxedSessions` | boolean | Required |

## AccountUser

| Field | Type | Presence |
| --- | --- | --- |
| `id` | string | Required |
| `username` | string | Required |
| `role` | string | Required |
| `timestamp` | date-time | Optional |
| `ui` | string | Optional |
| `apikey_rotated_at` | date-time | Optional |

## AuthSession

| Field | Type | Presence |
| --- | --- | --- |
| `user` | `AuthUser` | Required |
| `directives` | Array of string | Required |
| `version` | string | Required |
| `oauthClaims` | object | Optional |
| `oauthSubject` | string | Optional |
| `oauthResourceAuthenticated` | boolean | Optional |
| `claims` | Array of `Claim` | Optional |

## AuthUser

| Field | Type | Presence |
| --- | --- | --- |
| `id` | string | Required |
| `username` | string | Required |
| `email` | string | Required |
| `role` | string | Required |
| `avatarUrl` | string | Optional |

## Branding

| Field | Type | Presence |
| --- | --- | --- |
| `title` | string | Required |
| `logo` | string | Required |
| `favicon` | string | Required |
| `primaryColor` | string | Required |
| `secondaryColor` | string | Required |
| `accentColor` | string | Required |
| `companyName` | string | Required |
| `companyUrl` | string | Required |
| `companyLogoUrl` | string | Required |

## Claim

| Field | Type | Presence |
| --- | --- | --- |
| `type` | string | Required |
| `value` | string | Required |

## ContextGrant

| Field | Type | Presence |
| --- | --- | --- |
| `user_id` | string | Required |
| `username` | string | Required |
| `contextid` | string | Required |
| `label` | string | Optional |
| `role` | string | Required |
| `enabled` | boolean | Required |
| `avatarUrl` | string | Optional |
| `createdAt` | date-time | Optional |
| `updatedAt` | date-time | Optional |

## ContextItem

| Field | Type | Presence |
| --- | --- | --- |
| `item` | `ContextGrant` | Required |

## ContextItems

| Field | Type | Presence |
| --- | --- | --- |
| `items` | Array of `ContextGrant` or null | Required |

## ContextSessionItems

| Field | Type | Presence |
| --- | --- | --- |
| `items` | Array of `Session` or null | Required |
| `servers` | Array of `Session` or null | Required |
| `total` | integer | Required |
| `username` | string | Required |

## DisconnectStats

| Field | Type | Presence |
| --- | --- | --- |
| `total` | integer | Required |
| `recent` | integer | Required |
| `last_at` | date-time | Optional |
| `recent_times` | Array of date-time | Optional |
| `reset_at` | date-time | Optional |

## ListedUser

| Field | Type | Presence |
| --- | --- | --- |
| `id` | string | Required |
| `username` | string | Required |
| `role` | string | Required |
| `account_type` | string | Required |
| `description` | string | Required |
| `timestamp` | date-time | Required |
| `is_self` | boolean | Required |
| `apikey_configured` | boolean | Required |
| `apikey_rotated_at` | date-time or null | Required |

## LoginConfig

| Field | Type | Presence |
| --- | --- | --- |
| `appTitle` | string | Required |
| `accountSetup` | boolean | Required |
| `accountRegistration` | boolean | Required |
| `version` | string | Required |
| `loginLogo` | string | Required |
| `loginSubtitle` | string | Required |
| `loginWarning` | string | Required |
| `loginFooter` | string | Required |
| `loginLayout` | string | Required |
| `customCss` | string | Required |
| `fontAwesome` | string | Required |
| `googleFonts` | string | Required |
| `sqliteMigrationAvailable` | boolean | Required |
| `oauth` | `OAuthLogin` | Required |
| `branding` | `Branding` | Required |

## LoginResult

| Field | Type | Presence |
| --- | --- | --- |
| `user` | `LoginUser` | Required |
| `version` | string | Required |

## LoginUser

| Field | Type | Presence |
| --- | --- | --- |
| `username` | string | Required |
| `email` | string | Required |

## OAuthExchange

| Field | Type | Presence |
| --- | --- | --- |
| `success` | boolean | Required |
| `token` | string | Required |
| `token_type` | string | Required |
| `expires_in` | integer | Required |
| `username` | string | Required |

## OAuthLogin

| Field | Type | Presence |
| --- | --- | --- |
| `enabled` | boolean | Required |
| `loginUrl` | string | Required |

## User

| Field | Type | Presence |
| --- | --- | --- |
| `result` | string | Required |
| `id` | string | Required |
| `username` | string | Required |
| `role` | string | Required |
| `account_type` | string | Required |
| `description` | string | Optional |
| `apikey` | string | Optional |
| `apikey_generated` | boolean | Optional |
| `header` | string | Optional |
| `warning` | string | Optional |

## UserRole

| Field | Type | Presence |
| --- | --- | --- |
| `result` | string | Required |
| `id` | string | Required |
| `role` | string | Required |

## Users

| Field | Type | Presence |
| --- | --- | --- |
| `users` | Array of `ListedUser` or null | Required |
