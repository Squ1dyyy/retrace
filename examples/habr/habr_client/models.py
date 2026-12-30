"""Auto-generated Pydantic v2 models by Retrace.

Session ID: 20261230-habr-live-0e34e2
"""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class GetKekV2ArticlesMostReadingResponseArticleRefPostLabelData(BaseModel):
    url: Any | None = None


class GetKekV2ArticlesMostReadingResponseArticleRefPostLabel(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    type: str
    type_of: str = Field(alias="typeOf")
    title: str
    data: GetKekV2ArticlesMostReadingResponseArticleRefPostLabelData


class GetKekV2ArticlesMostReadingResponseArticleRefAuthor(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    fullname: str | None = None
    avatar_url: str | None = Field(default=None, alias="avatarUrl")
    speciality: str | None = None
    deleted: bool
    is_seo: bool = Field(alias="isSeo")


class GetKekV2ArticlesMostReadingResponseArticleRefStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    comments_count: int = Field(alias="commentsCount")
    favorites_count: int = Field(alias="favoritesCount")
    reading_count: int = Field(alias="readingCount")
    score: int
    votes_count: int = Field(alias="votesCount")
    votes_count_plus: int = Field(alias="votesCountPlus")
    votes_count_minus: int = Field(alias="votesCountMinus")
    reach: int
    readers: int
    ai_requests: int = Field(alias="aiRequests")


class GetKekV2ArticlesMostReadingResponseArticleRefHub(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    type: str
    title: str
    title_html: str = Field(alias="titleHtml")
    is_profiled: bool = Field(alias="isProfiled")
    related_data: Any | None = Field(default=None, alias="relatedData")


class GetKekV2ArticlesMostReadingResponseArticleRefRelatedDataVotePlus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesMostReadingResponseArticleRefRelatedDataVoteMinus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesMostReadingResponseArticleRefRelatedData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    vote: Any | None = None
    unread_comments_count: int = Field(alias="unreadCommentsCount")
    bookmarked: bool
    can_comment: bool = Field(alias="canComment")
    can_edit: bool = Field(alias="canEdit")
    can_view_votes: bool = Field(alias="canViewVotes")
    vote_plus: GetKekV2ArticlesMostReadingResponseArticleRefRelatedDataVotePlus = Field(
        alias="votePlus"
    )
    vote_minus: GetKekV2ArticlesMostReadingResponseArticleRefRelatedDataVoteMinus = Field(
        alias="voteMinus"
    )
    draft_reason: Any | None = Field(default=None, alias="draftReason")
    lock_reason: Any | None = Field(default=None, alias="lockReason")


class GetKekV2ArticlesMostReadingResponseArticleRefLeadDataImage(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    url: str
    fit: str
    position_y: int = Field(alias="positionY")
    position_x: int = Field(alias="positionX")


class GetKekV2ArticlesMostReadingResponseArticleRefLeadData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    text_html: str = Field(alias="textHtml")
    image_url: str = Field(alias="imageUrl")
    button_text_html: str = Field(alias="buttonTextHtml")
    image: GetKekV2ArticlesMostReadingResponseArticleRefLeadDataImage


class GetKekV2ArticlesMostReadingResponseArticleRefFlowNew(BaseModel):
    id: str
    title: str
    alias: str


class GetKekV2ArticlesMostReadingResponseArticleRefTag(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    title_html: str = Field(alias="titleHtml")


class GetKekV2ArticlesMostReadingResponseArticleRef(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    time_published: str = Field(alias="timePublished")
    is_corporative: bool = Field(alias="isCorporative")
    lang: str
    title_html: str = Field(alias="titleHtml")
    editor_version: str = Field(alias="editorVersion")
    post_type: str = Field(alias="postType")
    publication_type: str = Field(alias="publicationType")
    post_labels: list[GetKekV2ArticlesMostReadingResponseArticleRefPostLabel] = Field(
        alias="postLabels"
    )
    author: GetKekV2ArticlesMostReadingResponseArticleRefAuthor
    statistics: GetKekV2ArticlesMostReadingResponseArticleRefStatistics
    hubs: list[GetKekV2ArticlesMostReadingResponseArticleRefHub]
    flows: Any | None = None
    related_data: GetKekV2ArticlesMostReadingResponseArticleRefRelatedData = Field(
        alias="relatedData"
    )
    lead_data: GetKekV2ArticlesMostReadingResponseArticleRefLeadData = Field(alias="leadData")
    status: str
    planned_publish_time: Any | None = Field(default=None, alias="plannedPublishTime")
    is_seo: bool = Field(alias="isSeo")
    mode: str
    checked: Any | None = None
    moderation: Any | None = None
    format: str
    reading_time: int = Field(alias="readingTime")
    complexity: str | None = None
    is_in_blacklist: Any | None = Field(default=None, alias="isInBlacklist")
    flow_new: GetKekV2ArticlesMostReadingResponseArticleRefFlowNew = Field(alias="flowNew")
    tags: list[GetKekV2ArticlesMostReadingResponseArticleRefTag]


class GetKekV2ArticlesMostReadingResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    article_ids: list[str] = Field(alias="articleIds")
    article_refs: dict[str, GetKekV2ArticlesMostReadingResponseArticleRef] = Field(
        alias="articleRefs"
    )


class GetKekV2ArticlesByArticleIdResponseLeadDataImage(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    url: str
    fit: str
    position_y: int = Field(alias="positionY")
    position_x: int = Field(alias="positionX")


class GetKekV2ArticlesByArticleIdResponseLeadData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    text_html: str = Field(alias="textHtml")
    image_url: str = Field(alias="imageUrl")
    button_text_html: str = Field(alias="buttonTextHtml")
    image: GetKekV2ArticlesByArticleIdResponseLeadDataImage


class GetKekV2ArticlesByArticleIdResponsePostLabelData(BaseModel):
    url: Any | None = None


class GetKekV2ArticlesByArticleIdResponsePostLabel(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    type: str
    type_of: str = Field(alias="typeOf")
    title: str
    data: GetKekV2ArticlesByArticleIdResponsePostLabelData


class GetKekV2ArticlesByArticleIdResponseAuthorScoreStats(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    score: int
    votes_count: int = Field(alias="votesCount")


class GetKekV2ArticlesByArticleIdResponseAuthorPaymentDetails(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    payment_yandex_money: Any | None = Field(default=None, alias="paymentYandexMoney")
    payment_pay_pal_me: Any | None = Field(default=None, alias="paymentPayPalMe")
    payment_webmoney: Any | None = Field(default=None, alias="paymentWebmoney")


class GetKekV2ArticlesByArticleIdResponseAuthor(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    fullname: str | None = None
    avatar_url: Any | None = Field(default=None, alias="avatarUrl")
    speciality: Any | None = None
    deleted: bool
    is_seo: bool = Field(alias="isSeo")
    score_stats: GetKekV2ArticlesByArticleIdResponseAuthorScoreStats = Field(alias="scoreStats")
    rating: float
    related_data: Any | None = Field(default=None, alias="relatedData")
    contacts: list[Any]
    author_contacts: list[Any] = Field(alias="authorContacts")
    payment_details: GetKekV2ArticlesByArticleIdResponseAuthorPaymentDetails = Field(
        alias="paymentDetails"
    )
    donations_method: Any | None = Field(default=None, alias="donationsMethod")
    is_in_blacklist: Any | None = Field(default=None, alias="isInBlacklist")
    career_profile: Any | None = Field(default=None, alias="careerProfile")
    is_show_scores: bool = Field(alias="isShowScores")
    reach: str


class GetKekV2ArticlesByArticleIdResponseStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    comments_count: int = Field(alias="commentsCount")
    favorites_count: int = Field(alias="favoritesCount")
    reading_count: int = Field(alias="readingCount")
    score: int
    votes_count: int = Field(alias="votesCount")
    votes_count_plus: int = Field(alias="votesCountPlus")
    votes_count_minus: int = Field(alias="votesCountMinus")
    reach: int
    readers: int
    ai_requests: int = Field(alias="aiRequests")


class GetKekV2ArticlesByArticleIdResponseHub(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    type: str
    title: str
    title_html: str = Field(alias="titleHtml")
    is_profiled: bool = Field(alias="isProfiled")
    related_data: Any | None = Field(default=None, alias="relatedData")


class GetKekV2ArticlesByArticleIdResponseFlow(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title: str
    title_html: str = Field(alias="titleHtml")


class GetKekV2ArticlesByArticleIdResponseRelatedDataVotePlus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesByArticleIdResponseRelatedDataVoteMinus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesByArticleIdResponseRelatedData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    vote: Any | None = None
    unread_comments_count: int = Field(alias="unreadCommentsCount")
    bookmarked: bool
    can_comment: bool = Field(alias="canComment")
    can_edit: bool = Field(alias="canEdit")
    can_view_votes: bool = Field(alias="canViewVotes")
    vote_plus: GetKekV2ArticlesByArticleIdResponseRelatedDataVotePlus = Field(alias="votePlus")
    vote_minus: GetKekV2ArticlesByArticleIdResponseRelatedDataVoteMinus = Field(alias="voteMinus")
    draft_reason: Any | None = Field(default=None, alias="draftReason")
    lock_reason: Any | None = Field(default=None, alias="lockReason")
    can_moderate_comments: bool = Field(alias="canModerateComments")
    tracker_subscribed: bool = Field(alias="trackerSubscribed")
    email_subscribed: bool = Field(alias="emailSubscribed")


class GetKekV2ArticlesByArticleIdResponseTag(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    title_html: str = Field(alias="titleHtml")


class GetKekV2ArticlesByArticleIdResponseMetadata(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    styles_urls: list[Any] = Field(alias="stylesUrls")
    script_urls: list[Any] = Field(alias="scriptUrls")
    share_image_url: str = Field(alias="shareImageUrl")
    share_image_width: int = Field(alias="shareImageWidth")
    share_image_height: int = Field(alias="shareImageHeight")
    vk_share_image_url: str = Field(alias="vkShareImageUrl")
    schema_json_ld: str = Field(alias="schemaJsonLd")
    meta_description: str = Field(alias="metaDescription")
    main_image_url: Any | None = Field(default=None, alias="mainImageUrl")
    amp: bool
    custom_tracker_links: list[Any] = Field(alias="customTrackerLinks")


class GetKekV2ArticlesByArticleIdResponseCommentsEnabled(BaseModel):
    status: bool
    reason: Any | None = None


class GetKekV2ArticlesByArticleIdResponseFlowNew(BaseModel):
    id: str
    title: str
    alias: str


class GetKekV2ArticlesByArticleIdResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    time_published: str = Field(alias="timePublished")
    is_corporative: bool = Field(alias="isCorporative")
    lang: str
    title_html: str = Field(alias="titleHtml")
    lead_data: GetKekV2ArticlesByArticleIdResponseLeadData = Field(alias="leadData")
    editor_version: str = Field(alias="editorVersion")
    post_type: str = Field(alias="postType")
    post_labels: list[GetKekV2ArticlesByArticleIdResponsePostLabel] = Field(alias="postLabels")
    author: GetKekV2ArticlesByArticleIdResponseAuthor
    statistics: GetKekV2ArticlesByArticleIdResponseStatistics
    hubs: list[GetKekV2ArticlesByArticleIdResponseHub]
    flows: list[GetKekV2ArticlesByArticleIdResponseFlow]
    related_data: GetKekV2ArticlesByArticleIdResponseRelatedData = Field(alias="relatedData")
    text_html: str = Field(alias="textHtml")
    tags: list[GetKekV2ArticlesByArticleIdResponseTag]
    metadata: GetKekV2ArticlesByArticleIdResponseMetadata
    polls: list[Any]
    comments_enabled: GetKekV2ArticlesByArticleIdResponseCommentsEnabled = Field(
        alias="commentsEnabled"
    )
    rules_remind_enabled: bool = Field(alias="rulesRemindEnabled")
    votes_enabled: bool = Field(alias="votesEnabled")
    status: str
    planned_publish_time: Any | None = Field(default=None, alias="plannedPublishTime")
    is_seo: bool = Field(alias="isSeo")
    mode: str
    checked: Any | None = None
    has_pinned_comments: bool = Field(alias="hasPinnedComments")
    format: str
    banner: Any | None = None
    multiwidget: Any | None = None
    multiwidget_uuid: Any | None = Field(default=None, alias="multiwidgetUuid")
    reading_time: int = Field(alias="readingTime")
    complexity: str
    is_editorial: bool = Field(alias="isEditorial")
    flow_new: GetKekV2ArticlesByArticleIdResponseFlowNew = Field(alias="flowNew")
    linked_post_translation: Any | None = Field(default=None, alias="linkedPostTranslation")
    has_regional_restrictions: bool = Field(alias="hasRegionalRestrictions")
    can_explanation: bool = Field(alias="canExplanation")


class GetKekV2HubsResponseHubRefStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRef(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    pages_count: int = Field(alias="pagesCount")
    hub_ids: list[str] = Field(alias="hubIds")
    hub_refs: dict[str, GetKekV2HubsResponseHubRef] = Field(alias="hubRefs")
