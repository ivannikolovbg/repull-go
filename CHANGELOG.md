# Changelog

## 0.2.123 — 2027-01-01

- Airbnb booking settings: `instantBook.guestCategory` uses Airbnb's own values, `everyone`, `well_reviewed_guests` and `off`. A read returns `well_reviewed_guests` (was `experienced_guests_only`); a write still accepts the older `experienced_guests_only` and `recommended_guests_only`, which mean `well_reviewed_guests`. Same for Airbnb properties. Also picks up the other spec changes since the last release.

## 0.2.122 — 2027-01-01

- Vrbo house rules (`PUT /v1/channels/vrbo/listings/{id}/house-rules`): the request body declares its limits — every note at most 50 characters, `customRules` up to 3 rules of 1–150 characters, `maxGuests` / `maxAdults` 1–99, `minimumAge` 0–100. `vrbo.customRules` on listing content is now at most 150 characters per rule (was 500).
- `VrboCalendarJobQueued` (the `202` of a Vrbo-only calendar write) has an optional `warning` string, set when some nights were not written (e.g. nights after the end of the calendar, today + 1,095 days).
- Docs: current descriptions for the 1,095-day calendar horizon on calendar writes, the nightly `price` on Airbnb calendar reads, and the `fix` text of Vrbo refusals.

## 0.2.121 — 2026-12-31

- Docs: every example in the spec now uses made-up ids, confirmation codes, names and addresses (more real customer values had been copied into listing, reservation, conversation, message, review and channel-id examples). No change to any operation or schema shape.

## 0.2.120 — 2026-12-31

- Docs: spec examples use made-up ids (a real listing id had been copied into the `ListingPublishBookingAccepted` and listing-settings examples). Also picks up current descriptions for disconnecting a connection, applying mappings and deactivating a workspace.

## 0.2.119 — 2026-12-31

- Fix: batch rate-plan write models no longer re-declare `channels` or `ratePlanId` (the Booking.com-only rule is in the description).

## 0.2.118 — 2026-12-31

- Expedia rate plans: derived plans (`derived.kind` non_refundable | package, `alsoCreated`, `alreadyExisted`, `linkErrors`, catalog `derived.available`), `pricingModel` on rate plans, and per-guest `occupancyPrices` for Expedia rate plans on `PUT /v1/availability/{propertyId}`; errors `no_refundable_parent`, `derived_not_available`, `pricing_model_not_supported`.

## 0.2.117 — 2026-12-30

- Card vault: list/get/delete cards, one-time reveal link, workspace settings (`cardVault`), `card` on reservations, card-vault webhook events; `ratePlan.mealPlan` on reservations.
- `PaymentFailed` (BillingNoticeCode) is now generated as `BillingNoticeCodePaymentFailed`; the old name stays as a deprecated alias.

## 0.2.116 — 2026-12-30

- Listing settings: new `sameDayCutoff` (same-day booking cut-off, e.g. `{"time": "20:00"}` = no same-day bookings after 8 PM) on `GET` and `PATCH /v1/listings/{id}/settings`, top level and per channel (Expedia, Airbnb, Booking.com) — vanio-repull-api#1220.

## 0.2.115 — 2026-12-30

- Regenerated from the live spec (automated spec refresh).

## 0.2.114 — 2026-12-29

New endpoints:

- Seasonal rule groups: save a set of seasonal pricing rules once and reuse it across listings. `GET/POST /v1/pricing/seasonal-rule-groups`, `GET/PUT/DELETE /v1/pricing/seasonal-rule-groups/{id}`.
- `PUT /v1/listings/{id}/pricing`: apply seasonal rule groups to a listing, or remove them.
- `GET /v1/listings/{id}/pricing/length-of-stay/prices` (beta): read back the length-of-stay prices Repull sent.
- `POST /v1/listings/{id}/pull/booking`: refresh a listing from Booking.com.
- `PUT` / `PATCH /v1/channels/expedia/listings/{id}/connectivity`: turn Expedia Rate Auto-Renewal off or on for a listing.

New fields and request shapes:

- `PUT /v1/availability/{propertyId}` accepts an `operations[]` list (several changes in one request) and channel-scoped changes.
- `POST /v1/connect/booking/verify` accepts several Booking.com hotels in one request (bulk claim) and returns a result per hotel.
- `airbnbStanding` on listings, properties and Airbnb connections.
- `reputation` and `reputationAtBooking` on a reservation's primary guest, and `reputation` on inquiry guests.
- `roomAccessibilityFeatures` on Airbnb listing rooms (`GET /v1/channels/airbnb/listings/{id}/rooms`).
- Airbnb alterations show the host payout before and after the change (`originalHostPayout`, `newHostPayout`).
- Expedia: property list items, promotions, and Expedia versions of the invalid-card and guest-misconduct reports.

Type changes (check your code if you compare these as numbers):

- `Transaction.reservationId` and `Transaction.listingId` are now strings.
- `promotionId` is now a string.
- Invalid-card and guest-misconduct report bodies are now one shape per channel (Booking.com or Expedia).

## 0.2.113 — 2026-12-28

- Regenerated from the live spec (automated spec refresh).

## 0.2.112 — 2026-12-27

- Availability writes (`PUT /v1/availability/{propertyId}`, `PATCH /v1/availability/batch`): a channel entry can be `status: "skipped"` with `skipReason` (`pms_write_policy_off`, `pms_calendar_write_unsupported`, `pms_link_inactive`), and `synced.skipped` counts them. `GET /v1/listings/{id}/calendar-sync`: the same three values in `offReason`.

## 0.2.111 — 2026-12-26

- New: `GET /v1/reservations/{id}/virtual-card`
- Regenerated from the live spec (automated spec refresh).

## 0.2.110 — 2026-12-26

- Regenerated from the live spec (automated spec refresh).

## 0.2.109 — 2026-12-25

- New: `GET /v1/listings/{id}/settings`
- New: `PATCH /v1/listings/{id}/settings`
- Listing settings: `GetListingSettings`, `UpdateListingSettings` (and the `WithResponse` variants) with `UpdateListingSettingsJSONRequestBody`.
- Expedia: `Calendar` on Expedia property summaries (`ExpediaPropertyCalendarAccess`) and per-property `Properties` on the `account.calendar_access_changed` payload.
- Updated description of `policies.booking.advanceBooking` on `PUT /v1/listings/{id}/content`.
- Regenerated from the live spec.

## 0.2.108 — 2026-12-25

- New: `DELETE /v1/channels/airbnb/listings/{id}/seamless-entry`
- New: `GET /v1/channels/airbnb/listings/{id}/seamless-entry`
- New: `PUT /v1/channels/airbnb/listings/{id}/seamless-entry`
- Seamless Entry: `GetAirbnbListingSeamlessEntry`, `UpdateAirbnbListingSeamlessEntry`, `DisableAirbnbListingSeamlessEntry`; `ChannelDetails.Airbnb.SeamlessEntry` on reservations; webhook event `airbnb.seamless_entry.disconnected`.
- Booking.com properties and messaging and Vrbo listings responses are plain arrays again in the spec, so the regen workaround (`scripts/prepare-spec.py`) is removed.
- Regenerated from the live spec.

## 0.2.107 — 2026-12-25

- New: `DELETE /v1/channels/booking/listings/{id}/photos`
- New: `GET /v1/channels/airbnb/listings/{id}/optimize`
- New: `GET /v1/channels/airbnb/optimize`
- New: `GET /v1/channels/booking/listings/{id}/details`
- New: `GET /v1/channels/booking/listings/{id}/photos`
- New: `GET /v1/channels/booking/listings/{id}/quality`
- New: `GET /v1/channels/booking/listings/{id}/rooms`
- New: `GET /v1/listings/{id}/quality`
- New: `PATCH /v1/channels/booking/listings/{id}/photos`
- New: `POST /v1/channels/airbnb/listings/{id}/optimize/{opportunityId}`
- New: `POST /v1/channels/airbnb/optimize/bulk`
- New: `POST /v1/channels/booking/listings/{id}/photos`
- New: `PUT /v1/channels/booking/listings/{id}/details`
- New: `PUT /v1/channels/booking/listings/{id}/photos/cover`
- New: `PUT /v1/channels/booking/listings/{id}/photos/order`
- New: `PUT /v1/channels/booking/listings/{id}/rooms`
- Optimize for Airbnb: `GetAirbnbListingOptimize`, `DecideAirbnbOptimizeOpportunity`, `ListAirbnbOptimizeOpportunities`, `BulkDecideAirbnbOptimizeOpportunities` and the `AirbnbOptimize*` types; webhook events `airbnb.optimize.opportunities_refreshed`, `airbnb.optimize.window_started`, `airbnb.optimize.window_ended`.
- New fields: `ChannelClosures` (`ChannelClosure`) on availability days, `ChannelDetails.Airbnb.ExclusiveForAirbnb` on reservations, new `KeptClosed` reasons, `Host` on the Airbnb and unified listing quality responses.
- Regen: the generator now reads a prepared copy of the spec (`scripts/prepare-spec.py`), so list responses wrapped in `allOf` with `importNotice` generate again (the hourly spec refresh had failed since Dec 24).
- Regenerated from the live spec.

## 0.2.106 — 2026-12-24

Currency conversion for channel prices: `PUT /v1/listings/{id}/markups` accepts `fx` (`{ "enabled": true, "markupPct": 2 }`) to convert prices from the listing currency to the channel currency. Listing and markups reads carry `currency`, `channelCurrency` and `fx`. Booking.com setup (`create-property`) accepts `currency` and refuses one Booking.com does not allow for the country with `422 currency_not_allowed` (`valid_values`). Availability write results report per channel `currency`, `sourceCurrency`, `fxRate`, `fxRateDate`, `fxMarkupPct`, and `priceRefused` when a price was not sent because the currencies differ (`currency_mismatch` / `currency_conversion_unavailable`).

## 0.2.105 — 2026-12-23

- Regenerated from the live spec (automated spec refresh).

## 0.2.104 — 2026-12-22

One transactions ledger for every channel: `GET /v1/transactions` gains `account` / `account_id` (one connected account), `start_date` / `end_date` (filed date), `payout_id` (one payout and every line it paid), `confirmation_code` (every row for one reservation) and `include_total`; `platform` adds `expedia`. Each row carries `account` and channel-specific `details` (`airbnb`, `booking`, `vrbo`, `expedia`); the page carries `dataFreshness`. New `POST /v1/transactions/refresh` reads the ledger from the channels now (optional `platform`, `account`, `account_id`, `start_date`, `end_date`) and returns what happened to each account. See https://repull.dev/docs/api/transactions.

Newly deprecated (they keep working; responses carry `Deprecation: true` — see https://repull.dev/docs/channel-endpoints-migration): `GET`/`POST /v1/channels/airbnb/transactions`, `GET /v1/channels/booking/transactions`, `GET`/`POST /v1/channels/vrbo/transactions`, `GET /v1/channels/expedia/transactions`.

- Regenerated from the live spec (automated spec refresh).

## 0.2.103 — 2026-12-21

- Regenerated from the live spec (automated spec refresh).

## 0.2.102 — 2026-12-19

Unified availability and rates: new `GET /v1/availability` (many listings in one call: `listing_ids`, `source=channel`, `room_level`, `include`, `hotel_id`, `channel`), `GET /v1/availability/{propertyId}/jobs/{jobId}` and `GET`/`PUT /v1/listings/{id}/base-rates`. `PUT /v1/availability/{id}` gains the rate-plan write (`ratePlanId`, `occupancyPrices`, `minNightsArrival`/`maxNightsArrival`, `minAdvanceRes`/`maxAdvanceRes`, `closed`, `verify`, `currency`) and `channels: ["vrbo"]`; `PATCH /v1/availability/batch` takes `items[]`; `PATCH /v1/listings/{id}/rate-plans/{ratePlanId}` takes `occupancyRules`. The unified availability read gains `storedWindow`, `dataFreshness`, `fullStayRequired` and `source=channel`.

Newly deprecated (they keep working; responses carry `Deprecation: true` — see https://repull.dev/docs/channel-endpoints-migration): `GET`/`PUT /v1/channels/booking/availability`, `GET /v1/channels/airbnb/reservations`, `GET /v1/channels/airbnb/listings/{id}/availability`, `GET`/`PUT /v1/channels/vrbo/listings/{id}/availability`, `GET`/`PUT /v1/channels/vrbo/listings/{id}/rates`.

- Regenerated from the live spec (automated spec refresh).

## 0.2.101 — 2026-12-18

Booking.com review replies: reviews carry `replyStatus` (`pending`, `published`, `rejected`) and `replyStatusAt` — where the host's reply stands in Booking.com's moderation. `POST /v1/reviews/{id}/reply` returns them too; a review that already has a reply is `409 already_replied` carrying that reply, a score-only review is `422 reply_not_allowed`, a rejected reply is sent again as an edit (`409 reply_edit_unavailable` without an Extranet login), and a Booking.com refusal is `422 booking_rejected` with Booking.com's reason. See https://repull.dev/docs/reviews.

- Regenerated from the live spec (automated spec refresh).

## 0.2.100 — 2026-12-18

Listing content: `PUT /v1/listings/{id}/content` now declares every field it accepts — `space`, `guestAccess`, `interactionWithGuests`, `neighborhoodOverview`, `transit`, `notes`, `stayRules`, `checkinGuide`, `permits`; `details.propertySize`/`yearBuilt`/`numberOfFloors`/`listingFloor`/`directions`/`houseManual`/`wifiNetwork`/`wifiPassword`; `pricing.earlyBirdDays`/`earlyBirdDiscount`/`lastMinuteDays`/`lastMinuteDiscount`; `policies.damageDeposit`, `policies.petFee`, `policies.booking.copyFees`. Also carries the Vrbo-only `vrbo` object on listing content, `followUp` on the Vrbo publish job and the extra `sections` values on `POST /v1/listings/{id}/publish/vrbo`.

- Regenerated from the live spec (automated spec refresh).

## 0.2.99 — 2026-12-18

Booking.com setup: rename a property (`PATCH /v1/channels/booking/properties/{id}`); read a room's occupancy and bathrooms (`GET …/rooms/{roomId}`) and change them with the room rename (`maxGuests`, `maxAdults`, `maxChildren`, `bathrooms`, `bathroomDetails`); a rate plan's Booking.com pricing type (`pricingType`, `maxOccupancy`, `confirm` on `PATCH /v1/listings/{id}/rate-plans/{ratePlanId}`); `create-property` on `POST /v1/channels/booking/setup` takes the name, category, occupancy, rooms, advance booking, pricing type and accepted payment types; `PUT /v1/listings/{id}/content` takes `occupancy.maxAdults`/`maxChildren`/`bathroomDetails` and `policies.booking.advanceBooking`. See https://repull.dev/docs/channels/booking/setup.

- New: `GET /v1/channels/booking/properties/{id}/rooms/{roomId}`
- New: `PATCH /v1/channels/booking/properties/{id}`
- Regenerated from the live spec (automated spec refresh).

## 0.2.98 — 2026-12-18

Booking.com host profile: read and set the host profile, photo, host messages and languages spoken, on one property or all. See https://repull.dev/docs/channels/booking/host-profile.

- New: `DELETE /v1/channels/booking/properties/{id}/host-profile/photo`
- New: `GET /v1/channels/booking/properties/{id}/host-profile`
- New: `PUT /v1/channels/booking/host-profile`
- New: `PUT /v1/channels/booking/properties/{id}/host-profile`
- New: `PUT /v1/channels/booking/properties/{id}/host-profile/photo`
- Regenerated from the live spec (automated spec refresh).

## 0.2.97 — 2026-12-17

- New: `POST /v1/connect/streamline/credentials` — connect Streamline VRS (Partner OLB) with the token key, token secret and distributor code.
- `GET /v1/quotes`: `pricingSource` can be `pms` (a live quote from the PMS that manages the listing) and the new `provider` field names that PMS.
- Regenerated from the live spec (automated spec refresh).

## 0.2.96 — 2026-12-17

- `GET /v1/billing` and `GET /v1/usage/tier`: `billingUnit` (`listing` or `room`) and `billable` (`unit`, `quantity`, `listings`, `rooms`); `GET /v1/billing?include=listings` adds `billable.byListing`.
- New: `GET /v1/listings/{id}/calendar-settings`
- New: `PATCH /v1/listings/{id}/calendar-settings`
- Regenerated from the live spec (automated spec refresh).

## 0.2.95 — 2026-12-16

- Find reservations by confirmation code: `ListReservationsParams.ConfirmationCode` (exact match on the channel's code). `ConfirmationCodeCamel`, `StartDate` and `EndDate` are deprecated aliases.
- `GetAvailabilityParams.NumberOfDays` — how many days to return from the start date.
- `PropertyAvailabilityDay`: `MaxNights`, `ClosedToArrival`, `ClosedToDeparture`.
- `ListBookingReservations`: documents 422 and 429 answers.
- Deprecated (`// Deprecated:` doc comments, still working): `ListVrboReservations` (use `ListReservations` with `platform=vrbo`) and the Expedia listing availability and rate-plan methods.
- Regenerated from the live spec.

## 0.2.94 — 2026-12-16

- Booking.com charges: remove a charge with configuration null; copy_fees on create-property; Booking.com-only pets (policies.booking.allowsPets).
- `PUT /v1/channels/booking/charges`: `Charges` is now `UpdateBookingChargesJSONBody_Charges` with `PropertyCharges` / `RoomCharges` (was a slice); only the charge types named are changed.
- `POST /v1/channels/booking/setup` (`create-property`): `CopyFees` (default `true`).
- `PUT /v1/listings/{id}/content`: `Policies.Booking.AllowsPets` on `ListingContentUpdateRequest`.
- Regenerated from the live spec.

## 0.2.93 — 2026-12-16

- Webhooks: `workspaceScope` (`all` | `attached`) — send events only to attached workspaces, e.g. to keep staging and production apart. An attached endpoint with no workspaces receives nothing.
- `POST /v1/webhooks/{id}/test` can answer 409 `workspace_not_attached` when the endpoint would not receive the event.
- Regenerated from the live spec.

## 0.2.92 — 2026-12-16

- Airbnb checkout requests: new `PUT /v1/channels/airbnb/listings/{id}/checkout-guide` sets what the guest is asked to do before leaving (`requestsBeforeCheckout`) and the lock-up step (`lockUp: { enabled, detail }`); send only the fields to change, `null` clears one. The answer is what Airbnb holds after the write, read back.
- `GET …/house-rules` and `GET …/checkout-guide` take `source` (`live` reads Airbnb now, default `stored`). House rules now carry `requestsDuringStay`, `localRules`, `quietHours`, `requestsSource` and `requestsSyncedAt`; the checkout guide carries `requestsBeforeCheckout` and `lockUp`.
- `PUT …/house-rules` takes either the listing-wide rules (`requestsDuringStay`, `localRules`, `quietHours`, …) or the written rules for one language.
- Regenerated from the live spec.

## 0.2.91 — 2026-12-16

- Booking.com rooms: rename a room (`PATCH /v1/channels/booking/properties/{id}/rooms/{roomId}`) and list the names it can take (`GET …/rooms/{roomId}/names`), without touching prices or availability.
- Regenerated from the live spec.

## 0.2.90 — 2026-12-16

- `GET /v1/channels/airbnb/reservations/{code}`: the reservation now carries `guestAirbnbId` at the top level, the guest's Airbnb user id as a string (the number in the guest's airbnb.com profile URL). Same value as `airbnb.guestAirbnbId`; `null` when Airbnb has not given it.
- Removed `senderAvatar` from messages (`GET /v1/conversations/{id}/messages`) and `guestAvatar` from reviews (`GET /v1/reviews`, `GET /v1/reviews/{id}`). The API never returned them: Airbnb, Booking.com and Vrbo do not share guest photos. `guestProfilePicture` on Airbnb reservations is always `null`, and `senderAvatar` on message webhooks is only set for a teammate's message.
- Regenerated from the live spec.

## 0.2.89 — 2026-12-16

- Workspaces: `active` on `GET /v1/workspaces` (`true`, `false`, `all`) is now sent only when you set it. Left out, the API lists active workspaces only (deactivated ones hidden since 2026-12-15), and a lookup by `externalRef` also finds a deactivated workspace. The previous release sent `active=true` by default, so an `externalRef` lookup missed deactivated workspaces.
- Regenerated from the live spec.

## 0.2.88 — 2026-12-15

- `GET /v1/channels/booking/properties/{id}/rooms`: each rate plan now carries `policyCode`, Booking.com's own cancellation policy code. `policy` is named from that code with the same names `GET /v1/listings/{id}/rate-plans` uses (`flexible`, `non_refundable`, …), never from Booking.com's label. `policyCode` is `null` when `source` is `mirror`.
- Regenerated from the live spec.

## 0.2.87 — 2026-12-15

- Rate plans (Booking.com and Expedia): `GET/POST /v1/listings/{id}/rate-plans`, `GET /v1/listings/{id}/rate-plans/catalog`, `GET/PATCH/DELETE /v1/listings/{id}/rate-plans/{ratePlanId}`. Covers standalone and derived plans (`adjustPercent` against a parent), meal plans, cancellation policies, linked listings, deactivate and reactivate. New schemas: `RatePlan`, `RatePlanCreateRequest`, `RatePlanUpdateRequest`, `RatePlanListResponse`, `RatePlanResponse`, `RatePlanCatalogResponse`.
- Length-of-stay pricing: `GET/PUT /v1/listings/{id}/pricing/length-of-stay` (discount tiers for Airbnb, Booking.com and Vrbo) and `PUT /v1/listings/{id}/pricing/length-of-stay/prices` (beta).
- `GET /v1/listings/{id}`: `capabilities.ratePlans` and `capabilities.pricing.lengthOfStay`.
- Regenerated from the live spec.

## 0.2.86 — 2026-12-15

- Webhooks: `workspaceIds` on `POST /v1/webhooks` and `PATCH /v1/webhooks/{id}`, returned on `WebhookSubscription`. Limits an endpoint to chosen workspaces (your own workspace id and/or sub-workspace ids from `GET /v1/workspaces`), so staging and production sub-workspaces can have separate endpoints. `null` = every workspace (the default).
- Regenerated from the live spec.

## 0.2.85 — 2026-12-15

- Airbnb promotions: `PATCH /v1/listings/{id}/promotions/{promotionId}` takes `blackoutDates` (`{ add, remove }`, new `PromotionBlackoutDatesChange`) to block dates on Airbnb's top-rated-guests and mobile-only promotions; `Promotion` now returns `blackoutDates` and `blackoutQuota` (exact used / available blackout days per year)
- `GET /v1/listings/{id}/promotions` takes `status` (`enabled` | `disabled` | `all`) to include disabled promotions
- `POST /v1/listings/promotions/bulk` gains action `update` (with `blackoutDates`)
- Reservations: exact promotion usage per booking — `ReservationMoneyLine.promotionId`, new `ReservationPromotionLine`, `ReservationHostFinancials.promotions`
- Regenerated from the live spec.

## 0.2.84 — 2026-12-15

- New: `GET/PUT /v1/channels/airbnb/listings/{id}/contracts` (`get_airbnb_listing_contract`, `set_airbnb_listing_contract_reasons`) and `PUT/DELETE /v1/channels/airbnb/listings/{id}/contracts/{locale}` (`upload_airbnb_listing_contract`, `delete_airbnb_listing_contract`) — upload rental agreements to Airbnb listings per language, and follow Airbnb's review of each file
- New webhook: `listing.contract.status_changed`
- Regenerated from the live spec (automated spec refresh).

## 0.2.83 — 2026-12-15

- New: `GET /v1/channels/airbnb/listings/{id}/content-reviews` (`get_airbnb_content_reviews`) — what Airbnb flagged in a listing's house rules and checkout requests, with the exact text (`annotations`, `endIndex` inclusive) and how to fix it; `fieldTypes`, `source=live`
- `GET /v1/channels/airbnb/listings/{id}/house-rules` and `…/checkout-guide` carry `contentReview`
- New webhook: `listing.content_review.status_changed`
- Regenerated from the live spec (automated spec refresh).

## 0.2.82 — 2026-12-15

- New: `POST /v1/channels/airbnb/setup` (`airbnb_setup`) — create, add or link rooms, unlink, activate and delete Airbnb multi-unit properties
- New: `GET` / `PUT /v1/channels/airbnb/properties/{id}`
- New: `GET` / `POST` / `PATCH` / `DELETE /v1/channels/airbnb/properties/{id}/photos`
- `POST /v1/listings/{id}/publish/airbnb` accepts `airbnbPropertyId`; hotels carry `status` and `hostId`
- Regenerated from the live spec (automated spec refresh).

## 0.2.81 — 2026-12-14

- New: `GET /v1/reservations/guest-misconduct-categories`
- New: `POST /v1/reservations/{id}/guest-misconduct`
- New: `POST /v1/reservations/{id}/invalid-card`
- New: `POST /v1/reservations/{id}/no-show`
- Regenerated from the live spec (automated spec refresh).

## 0.2.80 — 2026-12-14

- Regenerated from the live spec (automated spec refresh).

## 0.2.79 — 2026-12-13

- Regenerated from the live spec (automated spec refresh).

## 0.2.78 — 2026-12-09

- Regenerated from the live spec (automated spec refresh).

## 0.2.77 — 2026-12-08

- Regenerated from the live spec: `syncEnabled` removed from the Airbnb and Booking.com listing-map requests (`map_airbnb_listing`, `map_booking_room`); the API ignores it if sent.
- Regenerated from the live spec (automated spec refresh).

## 0.2.76 — 2026-12-07

- Regenerated from the live spec: `StartConnectionImport` (`POST /v1/connections/{id}/imports`) now documents PMS connections (Hostaway, Guesty, Smoobu and the rest): the `full` and `listings` scopes, PMS connection handles for `id`, and `ReplacedImportId` for PMS imports. Doc comments only; no signature changes.

## 0.2.75 — 2026-12-06

- Regenerated from the live spec (automated spec refresh).

## 0.2.74 — 2026-12-05

- New: transaction rows (Airbnb, Vrbo and `/v1/transactions`) carry `collapsedLineCount` — on a `type: "inactive_listings"` row, how many lines on listings that are not billed it stands for.
- New: `payout.statementUnavailableReason` on transactions (`covers_inactive_listings`) says why a payout has no statement.
- New: `403 ListingInactive` on `GET /v1/transactions/{id}/statement`, `GET /v1/channels/airbnb/resolutions/{id}`, and `GET`/`DELETE` on `/v1/unit-blocks/{id}` and `/v1/group-holds/{id}` when the record belongs to an inactive listing.
- New: `PUT /v1/usage/spend-cap`
- Regenerated from the live spec (automated spec refresh).

## 0.2.73 — 2026-12-04

- Regenerated from the live spec (automated spec refresh).

## 0.2.72 — 2026-12-03

- Fixed: Expedia listing ids are strings, matching the API (`ListingId`, `UnitListingIds`, `RateSourceListingId` on the Expedia listing responses; `ListingIds`, `RateSourceListingId` on Expedia property room types).
- Regenerated from the live spec.

## 0.2.71 — 2026-12-02

- New: **Expedia (beta)** — the Expedia operations (`...Expedia...WithResponse`): the Partner Central connection and Connect sign-in, properties and room types, listing sections (photos, amenities, policies, fees, rate plans), rates and availability, reservations, guest messages, reviews and payments, and publishing a listing to Expedia.
- New: listing markups take `expedia` (with `propertyId`).
- Regenerated from the live spec.

## 0.2.70 — 2026-12-02

- New: several units in one booking — `Units` (`*[]ReservationUnitLine`: `ListingId`, optional `UnitId`, `Quantity`, per-line guests) and `GroupHoldId` on `ReservationCreateRequest` (`CreateReservation`); `Reservations` on `ReservationCreateResponse` lists every reservation created.
- Changed: `ReservationCreateRequest.ListingId` is now `*int` (optional — send it for one unit, or `Units` for several). Set it with a pointer: `ListingId: &listingID`.
- New: unit blocks — `ListUnitBlocks`, `CreateUnitBlock`, `GetUnitBlock`, `DeleteUnitBlock` (`/v1/unit-blocks`, `/v1/unit-blocks/{id}`); types `UnitBlock`, `UnitBlockCreateRequest`.
- New: group holds — `ListGroupHolds`, `CreateGroupHold`, `GetGroupHold`, `DeleteGroupHold` (`/v1/group-holds`, `/v1/group-holds/{id}`); types `GroupHold`, `GroupHoldCreateRequest`, `InventoryDeleted`.
- New: `Inventory` (`InventoryCapabilities`) on listing, reservation and connect-status capabilities.
- Regenerated from the live spec.

## 0.2.69 — 2026-12-02

- New: `PricingSource` (`QuotePricingSource`: `website` | `listing`) on `Quote` from `GetQuote`. A workspace with no booking website now gets a quote priced from the listing's own rates, fees and taxes (`pricingSource: listing`, `WebsiteId` null) instead of `422 quote_unavailable`.
- `guests` on `GetQuote` documented: omit it to price without a capacity check.
- Regenerated from the live spec.

## 0.2.68 — 2026-12-01

- New: `Country` (ISO 3166-1 alpha-2) and `Address` (`PostalAddress`) on the reservation's `PrimaryGuest` (`ReservationPrimaryGuest`). Both nullable; Booking.com reports them for the booker.
- Regenerated from the live spec.

## 0.2.67 — 2026-12-01

- New: `POST /v1/reservations/{id}/confirm` — confirm (reinstate) a reservation cancelled in Repull; `confirmedIn` on `reservation.updated`.
- Regenerated from the live spec (automated spec refresh).

## 0.2.66 — 2026-12-01

- Cancel a channel booking in Repull only (`scope: "repull"` on reservations cancel); `cancelledIn` on `reservation.cancelled`.
- Regenerated from the live spec (automated spec refresh).

## 0.2.65 — 2026-12-01

- Regenerated from the live spec (automated spec refresh).

## 0.2.64 — 2026-11-30

- New: `GET /v1/sandbox`
- New: `POST /v1/sandbox`
- Regenerated from the live spec (automated spec refresh).

## 0.2.63 — 2026-11-28

- Removed (no longer in the API): `POST /v1/migrations/channex`
- Regenerated from the live spec (automated spec refresh).

## 0.2.62 — 2026-11-27

- Regenerated from the live spec (automated spec refresh).

## 0.2.61 — 2026-11-26

- Regenerated from the live spec (automated spec refresh).

## 0.2.60 — 2026-11-24

- New: tiket.com channel — 16 operations: properties and room types, rates / availability / restrictions read and write (by property or by listing, read back after every write), reservations as tiket.com sent them, content, room mapping, full calendar sync and property setup; `POST /v1/listings/{id}/publish/tiket`; and the tiket.com Connect steps (claim a Hotel ID, list rooms, map rooms). Client methods: `ListTiketProperties`, `GetTiketProperty`, `ListTiketPropertyRooms`, `GetTiketAvailability`, `UpdateTiketAvailability`, `GetTiketListingPricing`, `UpdateTiketListingPricing`, `ListTiketReservations`, `GetTiketContent`, `MapTiketListings`, `SyncTiket`, `TiketSetup`, `PublishListingTiket`, `VerifyTiketClaim`, `ListTiketConnectRooms`, `MapTiketConnectRooms` (each with a `…WithResponse` variant). tiket.com amounts are `float64`.
- `Reservation.source` / `platform` and `GET /v1/properties?channel=` accept `tiket`.
- tiket.com children rates are paused at tiket.com's request: a rates write that includes `childPrices` returns 422 and nothing is sent.
- Fix: the `Reservation.source` / `platform` value for Booking.com is `booking` (was `booking.com`, which the API never returns); the constants are now `ReservationSourceBooking` / `ReservationPlatformBooking` (were `…BookingCom`).
- Docs: tiket.com room type codes (`RoomBookingId` from `ListTiketConnectRooms`) are free-form strings, kept exactly as tiket.com sends them.

## 0.2.59 — 2026-11-24

- Regenerated from the live spec (automated spec refresh).

## 0.2.58 — 2026-11-24

- New: `HospitableWebhook` schema and a `webhook` field on `Connection`, `ConnectStatus` and the `POST /v1/connect/hospitable/credentials` response: the URL the host adds in Hospitable for instant updates.
- Regenerated from the live spec (automated spec refresh).

## 0.2.57 — 2026-11-24

- Regenerated from the live spec (automated spec refresh).

## 0.2.56 — 2026-11-23

- New: `GET /v1/connect/pricelabs/session`
- New: `POST /v1/connect/pricelabs/key`
- Regenerated from the live spec (automated spec refresh).

## 0.2.55 — 2026-11-22

- New: `DELETE /v1/channels/vrbo/offers`
- New: `GET /v1/channels/airbnb/listings/{id}/cancellation`
- New: `GET /v1/channels/airbnb/listings/{id}/fees`
- New: `GET /v1/channels/airbnb/listings/{id}/house-rules`
- New: `GET /v1/channels/airbnb/listings/{id}/location`
- New: `GET /v1/channels/airbnb/listings/{id}/taxes`
- New: `GET /v1/channels/vrbo/listings/{id}/settings`
- New: `GET /v1/channels/vrbo/messaging`
- New: `GET /v1/channels/vrbo/messaging/{threadId}`
- New: `GET /v1/channels/vrbo/messaging/{threadId}/messages`
- New: `GET /v1/channels/vrbo/offers`
- New: `GET /v1/channels/vrbo/reviews`
- New: `POST /v1/channels/vrbo/messaging/{threadId}/messages`
- New: `POST /v1/channels/vrbo/offers`
- New: `POST /v1/listings/{id}/pull/vrbo`
- New: `PUT /v1/channels/airbnb/listings/{id}/cancellation`
- New: `PUT /v1/channels/airbnb/listings/{id}/fees`
- New: `PUT /v1/channels/airbnb/listings/{id}/house-rules`
- New: `PUT /v1/channels/vrbo/reviews/{id}`
- Regenerated from the live spec (automated spec refresh).

## 0.2.54 — 2026-11-21

Vrbo bookings on Airbnb's reservation endpoints: `GET /v1/channels/vrbo/reservations/{code}` (the booking as Vrbo shows it; `options=cancel|change|decline` for Vrbo's choices), `POST /v1/channels/vrbo/reservations/{code}` (accept, decline, cancel, extra charge, refund — `preview: true` returns Vrbo's own preview) and `POST /v1/channels/vrbo/alterations` (dates, times, guests, pets, price). `POST /v1/reviews/{id}/guest-review` also rates Vrbo guests (same body; Vrbo takes the ratings, not the text). The Vrbo payout ledger: `GET /v1/channels/vrbo/transactions` (every deposit with the bookings it paid, scheduled payouts) and `POST` to refresh it.

## 0.2.53 — 2026-11-21

Vrbo listing content on the Airbnb endpoints' names and verbs: `descriptions` (every language, `locale`), `details`, `permits`, `checkin-guide`, `checkout-guide`, `safety-disclosures`; photos (add, caption / move, delete, cover, order) and rooms (add, update, delete) as separate calls; the listing itself with its actions (push, unlist, relist, delete), `listings/map`, the Vrbo-only calendar (`availability`) and `connection`. Reads answer `{ data, dataFreshness }` from Repull's copy. The old section names (`description`, `property`, `registration`, `welcome-guide`, `translations`) are gone.

- New: `GET /v1/channels/vrbo/connection`
- New: `POST /v1/channels/vrbo/listings/map`
- New: `GET /v1/channels/vrbo/listings/{id}`
- New: `POST /v1/channels/vrbo/listings/{id}`
- New: `GET /v1/channels/vrbo/listings/{id}/availability`
- New: `PUT /v1/channels/vrbo/listings/{id}/availability`
- New: `GET /v1/channels/vrbo/listings/{id}/checkin-guide`
- New: `PUT /v1/channels/vrbo/listings/{id}/checkin-guide`
- New: `GET /v1/channels/vrbo/listings/{id}/checkout-guide`
- New: `DELETE /v1/channels/vrbo/listings/{id}/descriptions`
- New: `GET /v1/channels/vrbo/listings/{id}/descriptions`
- New: `PUT /v1/channels/vrbo/listings/{id}/descriptions`
- New: `GET /v1/channels/vrbo/listings/{id}/details`
- New: `PUT /v1/channels/vrbo/listings/{id}/details`
- New: `GET /v1/channels/vrbo/listings/{id}/permits`
- New: `PUT /v1/channels/vrbo/listings/{id}/permits`
- New: `DELETE /v1/channels/vrbo/listings/{id}/photos`
- New: `PATCH /v1/channels/vrbo/listings/{id}/photos`
- New: `POST /v1/channels/vrbo/listings/{id}/photos`
- New: `PUT /v1/channels/vrbo/listings/{id}/photos/cover`
- New: `PUT /v1/channels/vrbo/listings/{id}/photos/order`
- New: `DELETE /v1/channels/vrbo/listings/{id}/rooms`
- New: `POST /v1/channels/vrbo/listings/{id}/rooms`
- New: `GET /v1/channels/vrbo/listings/{id}/safety-disclosures`
- New: `PUT /v1/channels/vrbo/listings/{id}/safety-disclosures`
- Removed: `GET /v1/channels/vrbo/listings/{id}/description`
- Removed: `PUT /v1/channels/vrbo/listings/{id}/description`
- Removed: `PUT /v1/channels/vrbo/listings/{id}/photos`
- Removed: `GET /v1/channels/vrbo/listings/{id}/property`
- Removed: `PUT /v1/channels/vrbo/listings/{id}/property`
- Removed: `GET /v1/channels/vrbo/listings/{id}/registration`
- Removed: `PUT /v1/channels/vrbo/listings/{id}/registration`
- Removed: `GET /v1/channels/vrbo/listings/{id}/translations`
- Removed: `PUT /v1/channels/vrbo/listings/{id}/translations`
- Removed: `GET /v1/channels/vrbo/listings/{id}/welcome-guide`
- Removed: `PUT /v1/channels/vrbo/listings/{id}/welcome-guide`

## 0.2.52 — 2026-11-21

- New: `DELETE /v1/channels/vrbo/listings/{id}/videos`
- New: `GET /v1/channels/vrbo/listings/{id}/additional-info`
- New: `GET /v1/channels/vrbo/listings/{id}/amenities`
- New: `GET /v1/channels/vrbo/listings/{id}/booking-settings`
- New: `GET /v1/channels/vrbo/listings/{id}/cancellation`
- New: `GET /v1/channels/vrbo/listings/{id}/content`
- New: `GET /v1/channels/vrbo/listings/{id}/description`
- New: `GET /v1/channels/vrbo/listings/{id}/fees`
- New: `GET /v1/channels/vrbo/listings/{id}/house-rules`
- New: `GET /v1/channels/vrbo/listings/{id}/location`
- New: `GET /v1/channels/vrbo/listings/{id}/payment-terms`
- New: `GET /v1/channels/vrbo/listings/{id}/photos`
- New: `GET /v1/channels/vrbo/listings/{id}/pricing`
- New: `GET /v1/channels/vrbo/listings/{id}/property`
- New: `GET /v1/channels/vrbo/listings/{id}/protection`
- New: `GET /v1/channels/vrbo/listings/{id}/rates`
- New: `GET /v1/channels/vrbo/listings/{id}/registration`
- New: `GET /v1/channels/vrbo/listings/{id}/rooms`
- New: `GET /v1/channels/vrbo/listings/{id}/story`
- New: `GET /v1/channels/vrbo/listings/{id}/taxes`
- New: `GET /v1/channels/vrbo/listings/{id}/translations`
- New: `GET /v1/channels/vrbo/listings/{id}/videos`
- New: `GET /v1/channels/vrbo/listings/{id}/welcome-guide`
- New: `POST /v1/channels/vrbo/listings/{id}/videos`
- New: `PUT /v1/channels/vrbo/listings/{id}/additional-info`
- New: `PUT /v1/channels/vrbo/listings/{id}/amenities`
- New: `PUT /v1/channels/vrbo/listings/{id}/booking-settings`
- New: `PUT /v1/channels/vrbo/listings/{id}/cancellation`
- New: `PUT /v1/channels/vrbo/listings/{id}/description`
- New: `PUT /v1/channels/vrbo/listings/{id}/fees`
- New: `PUT /v1/channels/vrbo/listings/{id}/house-rules`
- New: `PUT /v1/channels/vrbo/listings/{id}/location`
- New: `PUT /v1/channels/vrbo/listings/{id}/payment-terms`
- New: `PUT /v1/channels/vrbo/listings/{id}/photos`
- New: `PUT /v1/channels/vrbo/listings/{id}/pricing`
- New: `PUT /v1/channels/vrbo/listings/{id}/property`
- New: `PUT /v1/channels/vrbo/listings/{id}/protection`
- New: `PUT /v1/channels/vrbo/listings/{id}/rates`
- New: `PUT /v1/channels/vrbo/listings/{id}/registration`
- New: `PUT /v1/channels/vrbo/listings/{id}/rooms`
- New: `PUT /v1/channels/vrbo/listings/{id}/story`
- New: `PUT /v1/channels/vrbo/listings/{id}/taxes`
- New: `PUT /v1/channels/vrbo/listings/{id}/translations`
- New: `PUT /v1/channels/vrbo/listings/{id}/welcome-guide`
- Regenerated from the live spec (automated spec refresh).

## 0.2.51 — 2026-11-20

- Regenerated from the live spec (automated spec refresh).

## 0.2.50 — 2026-11-19

- New: `GET /v1/listings/{id}/ical`
- Regenerated from the live spec (automated spec refresh).

## 0.2.49 — 2026-11-18

- Regenerated from the live spec (automated spec refresh).

## 0.2.48 — 2026-11-17

- Regenerated from the live spec (automated spec refresh).

## 0.2.47 — 2026-11-16

- Regenerated from the live spec (automated spec refresh).

## 0.2.46 — 2026-11-14

- Regenerated from the live spec (automated spec refresh).

## 0.2.45 — 2026-11-13

- New: `POST /v1/connections/{id}/imports`
- Regenerated from the live spec (automated spec refresh).

## 0.2.44 — 2026-11-12

- New: `POST /v1/workspaces/{workspaceId}/deactivate`
- New: `POST /v1/workspaces/{workspaceId}/reactivate`
- Regenerated from the live spec (automated spec refresh).

## 0.2.43 — 2026-11-12

- Regenerated from the live spec (automated spec refresh).

## 0.2.42 — 2026-11-11

- Message webhooks (`reservation.message.received`, `reservation.message.sent`, `reservation.message.updated`) now type every field they deliver: `externalThreadId`, `listingId`, `channel`, `messageId`, `externalMessageId`, `confirmationCode`, `direction`, `senderType`, `senderName`, `senderAvatar`, `translatedBody`, `isAutomated`, `aiGenerated`, `status` and `revision`. `threadId` is the numeric conversation id as a string (the old example showed `thr_…`); `reservationId` can be null.
- Regenerated from the live spec.

## 0.2.41 — 2026-11-11

- New: `GET /v1/reservations/summary` (`get_reservation_summary`) — bookings, nights, revenue, payout, average nightly rate, occupancy and cancellations for a period, optionally grouped by `month`, `listing` and/or `channel`. `as_of` gives a like-for-like pace comparison with last year.
- Reservation `ListingName`: the listing's name next to its id, on list, get and reservation webhooks.
- Regenerated from the live spec (also picks up the latest listing, markup and message changes).

## 0.2.40 — 2026-11-08

- Booking.com: `PUT /v1/channels/booking/availability` with `type: "derived-pricing"` now has a typed item, `BookingDerivedPricingUpdate`: `roomId`, `rateId`, `leadingOccupancy` and `occupancies[]` (`BookingOccupancyRule`: `persons`, `additional` or `percentage`, `round`). The response is `BookingDerivedPricingWriteResponse`, with the rules read back from Booking.com. A restriction-only `availability` write returns `BookingRestrictionWriteResponse`, which includes a read-back.
- Booking.com restrictions: `maxStay`/`maxStayArrival` are 0–90 and `minStay`/`minStayArrival` are 0–91. A value outside that range returns `422 restriction_out_of_range`.
- `GET /v1/channels/booking/properties/{id}/rooms`: rates carry `occupancyPricing`. Verification reports carry `rowsOmitted`. Regenerated from the live spec.

## 0.2.39 — 2026-11-06

- Conversations: `POST /v1/conversations/{id}/messages` takes an optional `account` — on Airbnb, send as exactly that connected account (the listing's owner or one of its co-hosts). Never swapped for another account: if it is disconnected or not on the listing, nothing is sent and the error says why.
- Conversations and listings carry `airbnbAccess` (new `AirbnbAccess` model): `defaultAccount` — the account that sends when none is named — and `accounts[]` with `account`, `name`, `role` (owner/cohost), `state` (connected/disconnected/never_connected) and `disconnectedAt`. Regenerated from the live spec.

## 0.2.38 — 2026-11-05

- Listings: `GET /v1/listings/{id}` returns `latitude` and `longitude` — the map pin in decimal degrees, as strings (null when the listing has no coordinates).
- Conversations: `account` is now documented on `GET /v1/conversations/{id}`. Regenerated from the live spec.

## 0.2.37 — 2026-11-03

- Availability: each day on a listing with units (Cloudbeds/Mews room type, Guesty multi-unit listing) carries `units: [{ id, available }]` — which unit is free that night.
- Listings: `parent` on a unit of a Guesty multi-unit listing; `units[].listingId` (the unit's own listing).

## 0.2.36 — 2026-11-03

- Channel health `status` can now be `unknown`: the health numbers could not be read at that moment (HTTP 200, `message` gives the reason). Regenerated from the live spec.

## [0.2.35] - 2026-10-31

### Added
- `Reservation.AccessCodes` (`*[]ReservationAccessCode`): door codes from the PMS's lock manager (Guesty Locks Manager) — `Code`, `Type` (`guest` / `backup` / `other`), `Status`, `ValidFrom`, `ValidUntil`, `Locks`, `Source`, `UpdatedAt`. nil when codes are not read for the reservation.
- `Reservation.PmsReservationId`: the PMS's own reservation id (e.g. Guesty `_id`).
- `ListingChannel.Account`: which connected account each listing channel belongs to; `account.disconnected` payloads carry the account's `Listings`.
- `SubmitCiirusCredentials` (`POST /v1/connect/ciirus`).

### Changed
- Regenerated from the live spec.

## [0.2.34] - 2026-10-23

### Added
- Listing expansions on `ListListings` / `GetListing`: set `Include` to `"rooms,policies,rules,pricing,fees,taxes,photos"` (comma-separated, combinable with `content` / `details`). `Listing` gains `Rooms` (`*[]ListingRoom`), `Policies` (`*ListingPolicies`), `Rules` (`*ListingRules`), `Pricing` (`*ListingPricingSettings`), `Fees` (`*[]ListingFee`), `Taxes` (`*[]ListingTax`) and `Photos` (`*[]ListingContentPhoto`). Fees and taxes carry `ChargedPer` (`ChargePer`: `stay`, `night`, `guest`, `guest_night`); rules carry `AllowsBookingRequests` and `InstantBook`.

### Changed
- Regenerated from the live spec (also picks up `POST /v1/migrations/channex` and the `booking.unacknowledged`, `channel.degraded`, `channel.sync.failed` and `reservation.thread.assigned` webhook events).

## [0.2.33] - 2026-10-22

### Added
- `Property.AddressDetails` (`*PostalAddress`) on list/get properties: `line1`, `line2`, `city`, `state`, `postalCode`, `countryCode`. `line2` carries the apartment / unit number. The existing `address` string and `city` are unchanged.
- `Listing.Address` gains `Line1`, `Line2`, `State`, `PostalCode`, `CountryCode` next to `street` and `city`.

### Changed
- Regenerated from the live spec (also picks up the Plum Guide channel hidden until certified, and `calendar.updated` removed from webhook events).

## [0.2.32] - 2026-10-16

### Added
- Listing promotions — Airbnb and Booking.com in one model: `ListListingPromotions`, `CreateListingPromotion`, `GetListingPromotion`, `UpdateListingPromotion`, `DeleteListingPromotion`, `RefreshListingPromotions`, `GetListingPromotionCatalog`, `BulkListingPromotions` (`Promotion`, `PromotionCatalog`, `PromotionRules`, …). Guide: https://repull.dev/docs/promotions
- `listing.updated` area `promotions`.
- `ReservationMoneyLine.PromotionType` on discount lines produced by an Airbnb promotion.

## [0.2.31] - 2026-10-16

### Added
- Account import status: `Connection.import` carries each connected account's latest import run, and `GET /v1/connections/{id}/imports` lists an account's runs (`AccountImport`, `AccountImportStage`, `AccountImportCounts`). New webhook events `account.import.started`, `account.import.completed` and `account.import.failed`.
- Airbnb resolutions: `GET` and `POST /v1/channels/airbnb/resolutions`, `GET /v1/channels/airbnb/resolutions/{id}` (`Resolution`).
- `GET /v1/transactions/{id}/statement`.

Regenerated from the live spec.

## [0.2.30] - 2026-10-14

Regenerated against the live `https://api.repull.dev/openapi.json`:

- Reservations (`Reservation` and the `ReservationWebhookObject` on every `reservation.*` webhook) now carry `conversationId`, `externalThreadId` and `inquiryId`: the conversation the booking belongs to (the same id from inquiry through pre-approval to the confirmed booking) and the inquiry it came from.
- Reservations also carry `guestNotes`: what the guest wrote with the booking (on Booking.com, the estimated arrival time and special requests).
- Picks up any other spec changes since the previous release.

## [0.2.29] - 2026-10-12

Regenerated against the live `https://api.repull.dev/openapi.json`:

- New `GET /v1/billing` (`get_billing`): the workspace's plan, request limits, usage this period and `manageUrl`.
- `POST /v1/billing` (`create_billing_checkout`) now takes `plan` and returns `checkoutUrl`, the page where the owner upgrades.
- Picks up any other spec changes since the previous release.

## [0.2.28] - 2026-10-03

Regenerated against the live `https://api.repull.dev/openapi.json`. Spec examples no longer use real reservation, host or listing data: sample confirmation codes, host names and listing names are now fictional (`HMEXAMPLE1`, `Casey`, `Lakeview Loft`). No API changes.

## [0.2.27] - 2026-10-03

Regenerated against the live `https://api.repull.dev/openapi.json` — the PMS API surface for connected Guesty and Hostaway accounts:

- New `ClientWithResponses.UpdateGuestWithResponse` (`PATCH /v1/guests/{id}`, body `GuestUpdateRequest`, `JSON200 *GuestUpdateResponse`, `UpdateGuestParams.IdempotencyKey`): change a guest's `FirstName`, `LastName`, `Email`, `Phone` or `Language`. A guest linked to a connected PMS is changed there first; `Pms` lists each PMS written to.
- `GuestCreateRequest.Provider`: also create the guest in a connected PMS; `GuestCreateResponse.Pms` carries the PMS's guest id (`ExternalId`).
- New `PmsCapabilities`, returned as `Capabilities.Pms` on `Listing` (`GET /v1/listings/{id}`) and `ConnectStatus` (`GET /v1/connect/{provider}`): review replies, request accept/decline and pre-approval, listing content sections, guest create/update, message channel and attachments, calendar writes, payments and tasks.
- `Review.Pms` and the review reply response's `Pms`: the PMS a review was read from, and the PMS the reply went through.
- `ListingContentUpdateResponse.Pms`: per-section outcome when a PMS manages the listing.
- `SendMessageRequest.Channel` is now `*string` (a PMS's own channel names are accepted on PMS-relayed conversations); the `SendMessageRequestChannel` type and its constants are removed — pass the string directly.
- PMS routing notes on accept / decline, pre-approval, listing content and review reply.

## [0.2.26] - 2026-10-03

Regenerated against the live `https://api.repull.dev/openapi.json`:

- New `ClientWithResponses.SubmitTrackCredentialsWithResponse` (`POST /v1/connect/track/credentials`, body `SubmitTrackCredentialsJSONRequestBody`): connect a Track (TRACK Hospitality Software) account with `Credentials.Domain`, `ApiKey`, `ApiSecret` and optional `KeyType` (`server` / `channel`), `AuthMode` (`hmac` / `basic`), `HmacRealm`, `SecretIsBase64`, `PaymentTypeId`, `MoveReasonId`.
- New `RecheckBookingExtranetLoginWithResponse` (`POST /v1/connect/booking-extranet-login/recheck`) and `ResumeConnectWithResponse` (`GET /v1/connect/resume`).
- Track listed in the per-PMS reservation write tables.

## [0.2.25] - 2026-10-02

Regenerated against the live `https://api.repull.dev/openapi.json`:

- New `ClientWithResponses.QuoteReservationWithResponse` (`POST /v1/reservations/quote`, body `ReservationQuoteRequest`, `JSON200 *ReservationQuoteResponse`): price a stay and check availability in the PMS without booking. `Available == false` is an answer; read `Restrictions`.
- `ReservationCreateRequest` (used by `CreateReservationWithResponse`) gains the PMS booking fields `Adults`, `Children`, `Notes`, `TotalPrice`, `UnitId`, `Status` (`confirmed` / `tentative`), `SendConfirmationEmail`.
- Reservation write responses (create / update / cancel) carry a `pms` block describing what the PMS did with the write.
- `capabilities.reservations` on listing and connection responses (`create`, `change`, `cancel`, `quote`…).
- Connections expose `action` and `fixUrl`; Smoobu credentials accept `apiSecret`; new error codes (`pms_not_linked`, `pms_write_unsupported`, …).

**Type change (patch release):** reservation, listing and guest ids on reservation write responses (`id`, `listingId`, `guestId`) are now `*string`, where they were `*int`. The API returns them as strings; code that read them as integers must convert (e.g. `strconv.Atoi`).

## [0.2.19] - 2026-09-25

Regenerated against the live `https://api.repull.dev/openapi.json`:

- `GET /v1/listings/{id}/markups` and `PUT /v1/listings/{id}/markups` — a listing's markup per channel (Airbnb per listing, Booking.com per property), as a percentage; prices are re-sent to the channel on change.
- The `markup` field on Airbnb connections and Booking.com properties is documented as a fraction (`"0.35"` = +35%).
- `/v1/properties` is documented as the older name for `/v1/listings`.

## [0.2.18] - 2026-09-25

Regenerated against the live `https://api.repull.dev/openapi.json`:

- `Reservation.statusDetail` now says how every `cancelled` reservation ended: `declined`, `request_expired`, `request_voided`, `verification_failed`, `hold_voided`, `cancelled_by_guest`, `cancelled_by_host`, `cancelled_by_platform` — the same on `GET /v1/reservations` and in reservation webhooks.

## [0.2.17] - 2026-09-24

Regenerated against the live `https://api.repull.dev/openapi.json` (210 operations):

- `POST /v1/channels/booking/listings/map` — map a Booking.com room to a listing with an API key; the property's reservations import automatically.
- `/v1/channels/booking/content` rebuilt on Booking.com's Property Management APIs — types `photos`, `facilities`, `description`, `settings`, `policies`, `licences`, `checkin_methods`, `contacts`.
- `/v1/channels/booking/setup` — `check-readiness` and `advance` return `blockers`; `create-property` accepts `contact`.
- `PUT /v1/listings/{id}/content` — `rooms` (with beds) and `checkoutTasks`; `weeklyDiscount`/`monthlyDiscount` are percentages.
- `GET /v1/channels/booking/availability` and `…/listings/{id}/pricing` read per room by default.

## v0.2.16 — 2026-09-24

Regenerated against the live `https://api.repull.dev/openapi.json` (202 → 209 operations).

### Additive
- **Repull Migrate** — `ListMigrations`, `GetMigration`, `GetMigrationReport`, `GetMigrationChannelMap`,
  `RunMigrationImport`, `CheckMigrationCutover`, `CutoverMigration`, `DeleteMigration`.
- `CreateConnectSession` accepts `purpose: "migrate"`, `workspace`, `copy` and `scope`; the session returns `workspaceId`.
- `migration.completed` / `migration.failed` webhook events; child-workspace events carry `workspaceId`.
- `ConnectProvider.MigrationCapabilities`.

### Changed
- Airbnb permits write takes Airbnb's submission shape (`flow_slug` + `answers` keyed by `answer_key`).

### Removed
- `GetAtlasHealth` (endpoint retired).

## v0.2.15 — 2026-09-23

### Additive

- **Regenerated against the live spec (199 → 202 operations, nothing removed).**
  - `TakeListingOnline` / `TakeListingOffline` — `POST /v1/listings/{id}/online|offline`. Take a listing off sale, or put it back, on every connected channel in one call. This is **not** the same as deactivating a listing in Repull: going offline stops the listing taking bookings but leaves billing, plan limits and API access untouched, while `{"active": false}` does the opposite. Body is `ListingMarketStateRequest` (optional `HotelId`); the reply is `ListingMarketStateResponse` with a `[]ChannelMarketStateItem` — channels fail independently, so read each item's `Ok` rather than the HTTP status alone.
  - `BookingPropertyAction` — `POST /v1/channels/booking/properties/{id}` (`id` is a Repull listing id, not a Booking.com hotel id). Booking.com has no unlist, so `unlist` closes the mapped room across the forward window; `relist` re-syncs the true calendar rather than opening everything, so genuinely blocked dates stay blocked. Set `HotelId` when the listing maps to several properties, or the call is refused with `409 ambiguous_booking_mapping` and nothing is written.
- **Booking.com setup actions.** `POST /v1/channels/booking/setup` gains `create-property`, `add-room`, `add-unit` and `advance`.
- **Listing address + room type on create.** `ListingCreateRequest` gains `RoomTypeCategory`, `PropertyTypeCategory`, `PostalCode` (and the `Zipcode` alias); `ListingContentUpdateRequest.Address` gains `State` and `PostalCode`. Airbnb refuses to activate a listing that has not stated a room type.
- **Publish diagnostics.** `ListingPublishStatusChannel.PushError` (the channel's own reason for the last failed push, verbatim), `ListingPublishStatusConnection.LockedFields`, `ListingPublishStatusResponse.AddressReadiness` (`ListingAddressReadiness`).
- **Publish results.** New `BookingPublishResult` / `BookingPublishSectionError`; `AirbnbPublishResult` gains `Live` and `Warnings`. `Published: true` with `Live: false` is a real and common outcome — every content section landed but the listing was never activated, and `Warnings` says why. A nil `Live` is not `false`: the field is omitted when activation was never part of the operation.
- **Errors.** The error envelope gains `previous_code`.

### Compatibility

- `ListingPublishResponse` is now `ListingPublishBookingResponse` (the model behind `POST /v1/listings/{id}/publish/booking`); the old name is gone.

## v0.2.14 — 2026-09-22

### Additive

- **Regenerated against the live spec (191 → 199 operations, nothing removed).**
  - `ListInquiries` — `GET /v1/inquiries` (`Status` defaults to `open`; `all` for every state; `ListingId`, `ConversationId`, cursor pagination).
  - `PreapproveConversation` — `POST /v1/conversations/{id}/pre-approval` (optional `BlockInstantBooking`).
  - `CreateConversationSpecialOffer` / `GetConversationSpecialOffer` / `WithdrawConversationSpecialOffer` — `POST`/`GET`/`DELETE /v1/conversations/{id}/special-offers[/{offerId}]`.
  - `GetAirbnbOffer` — `GET /v1/channels/airbnb/offers?offerId=` (live Airbnb read by Airbnb id).
  - `AcceptReservationRequest` / `DeclineReservationRequest` — `POST /v1/reservations/{id}/accept|decline` for a pending Airbnb booking request.
- **Message attachments.** `SendMessageRequest.Attachments` (`[]SendMessageAttachment`, 1–5 files by public `https://` URL) on `SendConversationMessage`; the response echoes `SentAttachment`s.
- **Webhooks.** `WebhookEventTypeReservationRequestCreated`, `WebhookEventTypeReservationRequestUpdated`, `WebhookEventTypeInquiryCreated`, `WebhookEventTypeInquiryUpdated`, with `ReservationRequestCreatedEvent`, `ReservationRequestUpdatedEvent`, `InquiryCreatedEvent`, `InquiryUpdatedEvent` and `InquiryWebhookObject`.
- `Reservation` gains `StatusDetail` (`request_expired`) and `RespondBy`.

### Compatibility

- `CreateAirbnbOfferJSONBody` now declares the full offer shape (`ListingId`, `StartDate`, `Nights`, `TotalPrice`, `GuestDetails`) and uses the snake_case wire names the endpoint documents; it no longer carries `AdditionalProperties`.
- Three existing Airbnb methods changed signature because the spec now declares more of their inputs:
  - `AirbnbReservationAction(ctx, code, params *AirbnbReservationActionParams, body AirbnbReservationActionJSONRequestBody)` — the action body is now declared (it was always required by the API), plus an optional `Idempotency-Key` in `params`.
  - `CreateAirbnbOffer(ctx, params *CreateAirbnbOfferParams, body)` — optional `Idempotency-Key` in `params`; pass `nil` to keep the old behaviour.
  - `ListAirbnbThreadMessages(ctx, threadId, params *ListAirbnbThreadMessagesParams)` — optional `Cursor` / `All`; pass `nil` to keep the old behaviour.
- The short enum constants `Offer` / `Preapproval` were renamed by the generator to `CreateAirbnbOfferJSONBodyTypeOffer` / `...Preapproval`; deprecated aliases in `compat.go` keep the old names compiling.

## v0.2.13 — 2026-09-18

### Additive

- **Regenerated against the live spec (175 → 191 operations, nothing removed).** All 16 new operations are Airbnb listing content writes plus a new pull:
  - `GetAirbnbBookingSettings` / `UpdateAirbnbBookingSettings` — `GET`/`PUT /v1/channels/airbnb/listings/{id}/booking-settings`. Booking mode, cancellation policy (incl. `super_strict` and a separate `cancellationShortStayPolicy`), non-refundable, instant-book guest category, check-in window.
  - `GetAirbnbListingDetails` / `UpdateAirbnbListingDetails` — `GET`/`PUT .../details`. Property type group/category, room type category, bed/bath/room counts, quiet hours, check-in option (`category` + `instruction`), and read-only `lockedFields` naming what Airbnb refuses to change.
  - `ListAirbnbListingPermits` / `UpdateAirbnbListingPermits` — `GET`/`PUT .../permits`.
  - `ListAirbnbListingSafetyDisclosures` / `UpdateAirbnbListingSafetyDisclosures` — `GET`/`PUT .../safety-disclosures`.
  - `UpdateAirbnbListingPhoto` — `PATCH .../photos`; `ReorderAirbnbListingPhotos` — `PUT .../photos/order`; `SetAirbnbListingCoverPhoto` — `PUT .../photos/cover`.
  - `UpdateAirbnbListingRoom` — `PUT .../rooms`.
  - `UpdateAirbnbListingAmenities` — `PUT .../amenities`.
  - `UpdateAirbnbListingDescription` — `PUT .../descriptions`, per-locale (multiple description variants per listing).
  - `CancelAirbnbAlteration` — `POST /v1/channels/airbnb/alterations/{id}/cancel`.
  - `PullListingFromAirbnb` — `POST /v1/listings/{id}/pull/airbnb` (`ListingPullAirbnbRequest` → `ListingPullResponse`).
- **Alteration create gains a listing-transfer path.** `AirbnbAlterationCreateRequest` (see BREAKING below) adds `ListingId` (Repull id, translated + ownership-checked) and `AirbnbListingId` (Airbnb id directly) to move a reservation to a different listing, plus `TotalPrice` to override the alteration's total.
- **`?include=thumbnail`** on both `GET /v1/listings` and `GET /v1/properties` — adds `thumbnailUrl` to each row, including inactive listings (which otherwise carry identity fields only). `GET /v1/properties` also keeps its existing `?include=amenities`.
- **`AirbnbConnection.SyncCategory` / `.Writable`** — `syncCategory` (`none` / `sync_rates_and_availability` / `sync_all`) is Airbnb's own per-listing sync authorization, reported per listing even within one connected account. `writable` is `false` exactly when `syncCategory` is `none`; check it before a portfolio-wide push instead of discovering it one `403` at a time.
- **Per-account scoping.** `?account_id=` filters/targets a single Airbnb account across the affected list and write endpoints; `dataFreshness.accounts[]` (`AirbnbAccountFreshness`) reports sync recency per connected account instead of only account-wide.
- **Reservation stay terms.** Airbnb reservations now carry cancellation policy and check-in/checkout time fields alongside the existing dates.
- **New typed error responses**, declared wherever they apply: `403 listing_not_api_connected` (`ListingNotApiConnected` — write refused locally because `syncCategory` is `none`, never reaches Airbnb), `422 airbnb_rejected` (`AirbnbRejected`), `403 connection_reauth_required` (`ConnectionReauthRequired`), `429 airbnb_rate_limited` (`AirbnbRateLimited`).
- **Unlist/relist lifecycle actions** — `AirbnbListingActionRequestAction` gains `unlist`/`relist`; `AirbnbListingLifecycleResponse` reports the resulting `action` and `channel`.
- **Typed publish result.** `AirbnbPublishResult` (`published`, `sections`, `errors []PublishSectionError`, `lockedFields`, `reason`) replaces an untyped publish outcome for `PublishListingToAirbnb` — `Errors`/`Sections` show exactly which sections landed and which didn't, and `LockedFields` tells you which Airbnb-locked attributes to stop retrying.

### BREAKING

- **`CreateAirbnbAlterationJSONBody` was removed** — the spec moved the alteration-create request body from an inline schema to the named component `AirbnbAlterationCreateRequest`. `CreateAirbnbAlterationJSONRequestBody` (what `CreateAirbnbAlteration`/`CreateAirbnbAlterationWithResponse` actually take) is unaffected — it's still a type alias, now pointing at the new name, so existing calls compile unchanged. Code that referenced the old struct name directly still compiles: a `Deprecated: use AirbnbAlterationCreateRequest` alias was added to `repull/compat.go` (`TestRenamedAlterationRequestAliasStillCompiles` in `repull/compat_test.go` proves it).
- No exported client methods were removed or had their signatures changed in this regen — only the one type rename above.

## v0.2.12 — 2026-09-15

### Additive

- **Regenerated against the live spec (174 → 175 operations).**
- `SetListingsStatus` / `SetListingsStatusWithResponse` — `POST /v1/listings/status`. Activate or deactivate up to 500 listings in one all-or-nothing call (`ListingStatusBatchRequest{ListingIds, Active}` → `ListingStatusBatchResponse{Active, Updated, Unchanged}`).
- `DeleteConnectionParams.AccountId` — optional `accountId` query param on `DELETE /v1/connect/{provider}`, required when a workspace has more than one account for the provider. The `200` response is now typed (`Disconnected`, `Provider`, `AccountId`, `ListingsDeactivated`); the account's listings are deactivated, not deleted.
- `ConnectStatus.Accounts` — every Airbnb account the workspace has connected.
- New `403 listing_inactive` error response (`ListingInactive`), declared on 83 operations.
- Airbnb calendar operations gain `BusySubtype`; `AirbnbPricingWriteRequest.ModelType` is now an enum.

### Changed

- Lists default to active listings: `GET /v1/listings` accepts `status=active|inactive|archived|all`, `GET /v1/properties` accepts `status=active|inactive|all`. Inactive rows carry identity fields only; reading or writing an inactive listing returns `403 listing_inactive`.
- Airbnb calendar writes (`PUT .../pricing`, `PUT .../availability`) validate more strictly (unknown fields such as `price` are refused with `422 invalid_params`) and declare new errors: `422 airbnb_rejected`, `403 connection_reauth_required`, `429 airbnb_rate_limited`.
- Sending `accessType` to `POST /v1/connect/airbnb` now locks the consent screen to that tier; omit it to let the host choose.
- **`DeleteConnection` / `DeleteConnectionWithResponse` take a `*DeleteConnectionParams` argument** after `provider` (pass `nil` to omit `accountId`). This is a signature change for existing callers.
- **Enum constants renamed by the generator.** A new enum with an overlapping value made oapi-codegen switch six constants to their type-prefixed names: `FullAccess`/`Messaging`/`ReadOnly` → `CreateConnectionJSONBodyAccessType{FullAccess,Messaging,ReadOnly}`, and `Availability`/`DerivedPricing`/`Rates` → `BookingAvailabilityUpdateRequestType{Availability,DerivedPricing,Rates}`. The old names still compile as deprecated aliases in `repull/compat.go`.

### Deprecated

- Booking.com webhooks endpoints (`GET`/`POST`/`DELETE /v1/channels/booking/webhooks`) are deprecated and always return `403`.
- The six short enum constant names listed above.

## v0.2.11 — 2026-09-11

### Fix

- **Regenerated against the live spec — 19 schema corrections, no path/operation change (still 124 paths / 174 operations).** Ten fields were `snake_case` in the SDK but the live API has always sent camelCase — the SDK now matches: `dataFreshness`, `lastSyncedAt`, `fixUrl`, `nextCursor`, `hasMore`, `monthlyRequests`, `dailyAiRequests`, `dailyAi`, `dynamicPricingListings`, `resetsAt`.
- **`BookingPropertyListResponse`, `BookingConversationListResponse`, `VrboListingListResponse` are now bare array type aliases** (`= []BookingProperty` etc.), matching what these three endpoints actually return. Previously generated as `{data, pagination}` wrapper structs, which never matched the wire response.
- **Four id fields are now `*string`, not `*int`:** `AirbnbAlteration.Id`, `AirbnbAlteration.ReservationId`, `AirbnbConnection.Id`, `AirbnbListing.ListingId`.
- **`Property.Latitude` / `Property.Longitude` are now `*string`** (decimal degrees as a string), not `*float64`.
- `scripts/check-spec-freshness.py` now diffs schema shapes, not just the path/operation inventory, so drift like this fails CI going forward instead of only catching added/removed endpoints.

### Note

- Jumping v0.2.8 → v0.2.11: `v0.2.9` and `v0.2.10` are already published git tags (cut 2026-07-30, before this file's `v0.2.7`/`v0.2.8` entries were written) pointing at unrelated commits — this changelog's numbering had drifted ahead of the actual tag history. Picking `v0.2.11` avoids colliding with an existing tag; it does not itself re-tag anything.

## v0.2.8 — 2026-09-11

### Additive

- **Regenerated against the live spec (170 → 174 operations).** Four write operations were added to the API as new methods on paths that already existed for `GET`, so the path count is unchanged at 124 and only the operation count moved:
  - `CreateGuest` / `CreateGuestWithResponse` — `POST /v1/guests`
  - `CreateReservation` / `CreateReservationWithResponse` — `POST /v1/reservations`
  - `UpdateReservation` / `UpdateReservationWithResponse` — `PATCH /v1/reservations/{id}`
  - `SendConversationMessage` / `SendConversationMessageWithResponse` — `POST /v1/conversations/{id}/messages`
- All three creating calls accept `IdempotencyKey` on their `*Params` struct. Send a unique string per distinct request: a repeat with the same key replays the stored response for 24 hours, a reuse with a changed payload returns `422 idempotency_key_reused`, and a reuse while the first request is in flight returns `409 idempotency_key_in_use`.
- No previously generated method was removed (229 → 237 `ClientWithResponses` methods).

## v0.2.7 — 2026-09-11

### Fix

- **Regenerated against the live spec (102 → 124 paths).** Removed the two dead `/v1/sandbox/*` paths (the sandbox was deleted from the API; `sk_test_*` keys now return 401). Added the 24 paths that were missing from the SDK: `PATCH /v1/availability/batch`, Airbnb alteration accept/decline, `GET /v1/channels/booking/properties/{id}/rooms`, credentials endpoints for the ten `/v1/connect/{provider}/credentials` PMS integrations, `POST /v1/connect/booking/callback`, `GET /v1/health/{atlas,auth,mcp,webhooks}` and `GET /v1/health/channels/{channel}`, listing photo upload endpoints, `GET /v1/quotes`, and `POST /v1/reviews/{id}/reply`.
- **`scripts/regen.sh` now points at the canonical spec URL** (`https://api.repull.dev/openapi.json`) instead of a second, previously-identical mirror path — this was a drift risk, not a behavior change. `REPULL_OPENAPI_URL` still overrides it.
- Dropped `sk_test_*` / sandbox mentions from doc comments, the test suite, the `connect_airbnb` example, and the README — the sandbox no longer exists; use `sk_live_*` everywhere.

## v0.2.6 — 2026-06-25

### Additive

- **Booking.com hosted Connect.** `POST /v1/connect/{provider}` (`CreateConnection`) now supports `provider = booking` for the hosted connect session, alongside the existing room-mapping helpers (`MapConnectBookingRooms`, `ListConnectBookingRooms`, plus the `/verify` and `/rooms` flows). `CreateConnectionJSONBody.RedirectUrl` is documented as Airbnb + Booking.com — where to redirect the user after the hosted connect flow completes.
- **`channel` filter on `GET /v1/properties`.** New `ListPropertiesParams.Channel` query param (`ListPropertiesParamsChannel`: `airbnb` / `booking` / `vrbo`) restricts results to properties with an active link on the given OTA. Omit to include every channel.
- **`channels` on `Property`.** New `Channels *[]string` field listing the OTAs each property is actively published on (e.g. `airbnb`, `booking`, `vrbo`); empty when the property has no active channel links.

### Note

- Regenerating against the new channel enum caused oapi-codegen to prefix the `ListReviewsParamsPlatform` constants. If you referenced the bare `Airbnb` / `Booking` / `Vrbo` constants for `ListReviews`, switch to `ListReviewsParamsPlatformAirbnb` / `...Booking` / `...Vrbo`. The enum values (`"airbnb"`, etc.) are unchanged.

## v0.2.5 — 2026-06-24

### Additive

- Add `messaging` Airbnb Connect access scope (read + send guest messages, no property management). Regenerated against the live spec; `CreateConnectionJSONBodyAccessType` now includes the `Messaging` value alongside `ReadOnly` and `FullAccess`. Unlike `full_access`, the `messaging` scope does not hold exclusive property management, so it can coexist with another app (e.g. an existing PMS) on the same Airbnb account.

## v0.2.4 — 2026-05-15

### Additive

- **`PaymentRequired` type added.** New 402 error envelope type alias (`type PaymentRequired = Error`) generated alongside the existing `BadRequest` / `Unauthorized` / `NotFound` / `TooManyRequests` aliases. Surfaces when the API returns `402 Payment Required` with `error.code = "listings_limit_exceeded"` for over-cap customers. Unlike 429, 402 is NOT a "wait and retry" condition — `Retry-After` is not set. Recovery: `DELETE` listings under the cap or upgrade at `repull.dev/dashboard/billing`. `/v1/health`, `/v1/usage/*`, and any `DELETE` are exempt. The 402 envelope mirrors `rate_limit_exceeded` and adds `tier`, `limit`, `active_listings`, `upgrade_url`. Tracks repull-api PR #66.

## v0.2.2 — 2026-05-07

### Additive

- **`?include=amenities` on `GET /v1/listings/{id}` and `GET /v1/properties/{id}`.** Both endpoints now expose an `Include` query param with the canonical `amenities` value. When passed, responses populate the new `Amenities *[]ListingAmenity` field on `Listing` and `Property` from the unified `listings_amenities` cache. Unknown include values return 422.
- **New `ListingAmenity` type.** Single amenity row from the unified `listings_amenities` table, with `amenityKey`, `isPresent`, and optional metadata. Surfaced on listing + property detail endpoints when `?include=amenities` is requested.

Refs: repull-api #59 (listings include), repull-api #61 (properties include).

## v0.2.0 — 2026-05-02

**MAJOR — coordinated breaking-change release across the Repull SDK fleet (TS, Python, PHP, Ruby, .NET, Go).** The Repull API converged on a single canonical envelope shape, camelCase field names, and string-typed IDs. This version of the Go SDK regenerates against that converged spec.

### Breaking

- **Canonical pagination envelope.** All list responses now look like `{ data: [...], pagination: { nextCursor, hasMore, total? } }`. `nextCursor` and `hasMore` are required; `total` is omitted when `?include_total=false`. Code that walked old per-endpoint shapes (e.g. `MarketsListResponse.Markets`, `MarketsListResponse.TotalInFilter`) must be updated to read `Data` / `Pagination.Total`.
- **camelCase across the board.** All response field names are camelCase (`checkIn`, `checkOut`, `confirmationCode`, `guestId`, `listingId`, `createdAt`, `nextCursor`, `hasMore`, `totalPrice`, `guestDetails`). Generated Go struct field names are `CamelCase` (oapi-codegen convention) with `json:"camelCase"` tags. Snake-case JSON tags are gone.
- **All IDs are strings.** `Reservation.Id`, `Reservation.GuestId`, `Reservation.ListingId`, `Review.Id`, etc. are now `string` (not `int`/`*int`). Any consumer that did integer arithmetic, formatting with `%d`, or numeric comparison on IDs must switch to string handling.
- **`POST /v1/connect/{provider}` response field rename.** `oauthUrl` → `url`. The body now contains `{ url, sessionId, ... }`. Code reading the OAuth consent URL field by name must update.
- **`GET /v1/markets` envelope change.** `markets` → `data`; `total_in_filter` → `pagination.total`. The list shape now matches every other list endpoint.
- **`GET /v1/reviews/{id}` returns a bare `Review` object.** Previously wrapped — now it is just the `Review` schema directly. Consumers that did `resp.JSON200.Review` (or similar wrapper field) should switch to using the `Review` fields directly off `JSON200`.
- **`/v1/channels/airbnb/*` list endpoints adopt the canonical envelope.** Listings, reservations, threads, messages, photos, and reviews now all return `{ data, pagination }` instead of bespoke per-endpoint top-level keys.
- **`Error` envelope shape.** The generated `Error` type's inner `Error` struct is no longer a pointer, and `Message` / `Code` / `Fix` / `DocsUrl` / `RequestId` are now non-pointer `string`. Existing call-sites that did `*err.Detail.Error.Message` or `err.Detail.Error != nil` must drop the deref / nil check. `helpers.go` and `helpers_test.go` updated accordingly.
- **`Reservation.Id`, `ConfirmationCode`, `CheckIn`, `CheckOut`, `Currency`, `GuestId`, `ListingId`, `Status`, `CreatedAt`, `GuestDetails`, `TotalPrice`** are non-pointer (already moved in v0.1.2; reaffirmed and now string-typed where applicable).

### Additive

- **Full error envelope.** `Error.Error` now ships `code`, `message`, `fix`, `docs_url`, `request_id`, plus optional `did_you_mean`, `endpoint`, `field`, `retry_after`, `support`, `valid_params`, `valid_values`, `value_received` for high-quality machine-and-human-friendly errors.
- **Rate-limit headers (documented in spec).** Responses carry standard `x-ratelimit-*` and `Retry-After` headers; surface them via the `*HTTPResponse.Header` getters on any `*ClientResponse`.
- **`X-Schema` header on read endpoints** (carried over from v0.1.2). All list/get reads still accept `XSchema *XSchemaHeader` to remap the response into your own field names. Built-ins: `native`, `calry`, `calry-v1`. Custom schemas are managed via the `*CustomSchema` CRUD ops.
- **Custom schema CRUD** (carried over from v0.1.2): `CreateCustomSchema`, `ListCustomSchemas`, `GetCustomSchema`, `UpdateCustomSchema`, `DeleteCustomSchema` on `/v1/schema/custom`.
- **Connect detail / sessions / providers.** `ListConnectProviders`, `SelectConnectProvider`, `VerifyBookingHotel`, `ListConnectBookingRooms`, `MapConnectBookingRooms`. Booking.com hotel verification + room-mapping flow exposed.
- **Markets browse + calendar.** `ListMarketBrowse`, `GetMarket`, `GetMarketCalendar` — paginated browse, per-city detail, daily occupancy/ADR calendar.
- **Airbnb channel detail endpoints.** Per-listing pricing / availability GET+PUT, photo list / upload, threaded messaging (list threads, list messages, send), reservation detail + actions, review respond, sync trigger.
- **Spec source path moved** to `https://api.repull.dev/api/repull/openapi.json`. `scripts/regen.sh` updated; the legacy `https://api.repull.dev/openapi.json` URL is still served (alias) but no longer canonical.

### Migration

```diff
- resp, _ := client.GetV1ReservationsWithResponse(ctx, &repull.GetV1ReservationsParams{Limit: &limit})
+ resp, _ := client.ListReservationsWithResponse(ctx, &repull.ListReservationsParams{Limit: &limit})

- fmt.Printf("%d  %s\n", *r.Id, *r.ConfirmationCode)
+ fmt.Printf("%s  %s\n", r.Id, r.ConfirmationCode)

- if total := resp.JSON200.Pagination.Total; total > 0 { ... }       // now *int
+ if p := resp.JSON200.Pagination; p != nil && p.Total != nil && *p.Total > 0 { ... }

- if e.Detail != nil && e.Detail.Error != nil && e.Detail.Error.Message != nil {
-     msg := *e.Detail.Error.Message
+ if e.Detail != nil && e.Detail.Error.Message != "" {
+     msg := e.Detail.Error.Message
```

## v0.1.2 — 2026-05-02

- **Custom schemas (additive).** New CRUD ops on `/v1/schema/custom`: `CreateCustomSchema`, `ListCustomSchemas`, `GetCustomSchema`, `UpdateCustomSchema`, `DeleteCustomSchema`. Lets you create workspace-scoped field-mapping schemas that reshape any read response into your own field names.
- **`X-Schema` header on read endpoints.** All list/get reads gain an optional `XSchema *XSchemaHeader` param. Built-in values: `native` (default), `calry`, `calry-v1`. Custom schemas created via the new CRUD endpoints can be passed by name. Unknown / inactive names fall back to `native`.
- **8 new types:** `CustomSchema`, `CustomSchemaCreate`, `CustomSchemaCreateResponse`, `CustomSchemaDeleteResponse`, `CustomSchemaListResponse`, `CustomSchemaMappings`, `CustomSchemaSummary`, `CustomSchemaUpdate`.
- **BREAKING — Reservation shape drift fix.** Several `Reservation` fields are now non-pointer, matching what the live API actually returns: `Id`, `ConfirmationCode`, `CheckIn`, `CheckOut`, `Currency`, `GuestId`, `ListingId`, `Status`, `CreatedAt`, `GuestDetails`. Code that did `*r.Id` / `*r.ConfirmationCode` must drop the deref. `examples/quickstart` updated accordingly.

## v0.1.1 — 2026-05-01

- Added conversations, guests, and reviews endpoints.
- Cursor-paginated reservations (`?cursor=`).

## v0.1.0 — 2026-05-01

- Initial release. Bootstrapped Go SDK for Repull from `api.repull.dev/openapi.json`.
