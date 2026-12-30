"""Auto-generated Pydantic v2 models by Retrace.

Session ID: 20261230-habr-live-0e34e2
"""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1098806Author(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    fullname: Any | None = None
    avatar_url: str = Field(alias="avatarUrl")
    speciality: str
    deleted: bool
    is_seo: bool = Field(alias="isSeo")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1098806Statistics(BaseModel):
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


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1098806Hub(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    type: str
    title: str
    title_html: str = Field(alias="titleHtml")
    is_profiled: bool = Field(alias="isProfiled")
    related_data: Any | None = Field(default=None, alias="relatedData")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1098806RelatedDataVotePlus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1098806RelatedDataVoteMinus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1098806RelatedData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    vote: Any | None = None
    unread_comments_count: int = Field(alias="unreadCommentsCount")
    bookmarked: bool
    can_comment: bool = Field(alias="canComment")
    can_edit: bool = Field(alias="canEdit")
    can_view_votes: bool = Field(alias="canViewVotes")
    vote_plus: GetKekV2ArticlesMostReadingResponseArticleRefsNested1098806RelatedDataVotePlus = (
        Field(alias="votePlus")
    )
    vote_minus: GetKekV2ArticlesMostReadingResponseArticleRefsNested1098806RelatedDataVoteMinus = (
        Field(alias="voteMinus")
    )
    draft_reason: Any | None = Field(default=None, alias="draftReason")
    lock_reason: Any | None = Field(default=None, alias="lockReason")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1098806LeadDataImage(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    url: str
    fit: str
    position_y: int = Field(alias="positionY")
    position_x: int = Field(alias="positionX")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1098806LeadData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    text_html: str = Field(alias="textHtml")
    image_url: str = Field(alias="imageUrl")
    button_text_html: str = Field(alias="buttonTextHtml")
    image: GetKekV2ArticlesMostReadingResponseArticleRefsNested1098806LeadDataImage


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1098806FlowNew(BaseModel):
    id: str
    title: str
    alias: str


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1098806Tag(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    title_html: str = Field(alias="titleHtml")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1098806(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    time_published: str = Field(alias="timePublished")
    is_corporative: bool = Field(alias="isCorporative")
    lang: str
    title_html: str = Field(alias="titleHtml")
    editor_version: str = Field(alias="editorVersion")
    post_type: str = Field(alias="postType")
    publication_type: str = Field(alias="publicationType")
    post_labels: list[Any] = Field(alias="postLabels")
    author: GetKekV2ArticlesMostReadingResponseArticleRefsNested1098806Author
    statistics: GetKekV2ArticlesMostReadingResponseArticleRefsNested1098806Statistics
    hubs: list[GetKekV2ArticlesMostReadingResponseArticleRefsNested1098806Hub]
    flows: Any | None = None
    related_data: GetKekV2ArticlesMostReadingResponseArticleRefsNested1098806RelatedData = Field(
        alias="relatedData"
    )
    lead_data: GetKekV2ArticlesMostReadingResponseArticleRefsNested1098806LeadData = Field(
        alias="leadData"
    )
    status: str
    planned_publish_time: Any | None = Field(default=None, alias="plannedPublishTime")
    is_seo: bool = Field(alias="isSeo")
    mode: str
    checked: Any | None = None
    moderation: Any | None = None
    format: str
    reading_time: int = Field(alias="readingTime")
    complexity: Any | None = None
    is_in_blacklist: Any | None = Field(default=None, alias="isInBlacklist")
    flow_new: GetKekV2ArticlesMostReadingResponseArticleRefsNested1098806FlowNew = Field(
        alias="flowNew"
    )
    tags: list[GetKekV2ArticlesMostReadingResponseArticleRefsNested1098806Tag]


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1125872Author(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    fullname: str
    avatar_url: str = Field(alias="avatarUrl")
    speciality: str
    deleted: bool
    is_seo: bool = Field(alias="isSeo")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1125872Statistics(BaseModel):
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


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1125872Hub(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    type: str
    title: str
    title_html: str = Field(alias="titleHtml")
    is_profiled: bool = Field(alias="isProfiled")
    related_data: Any | None = Field(default=None, alias="relatedData")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1125872RelatedDataVotePlus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1125872RelatedDataVoteMinus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1125872RelatedData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    vote: Any | None = None
    unread_comments_count: int = Field(alias="unreadCommentsCount")
    bookmarked: bool
    can_comment: bool = Field(alias="canComment")
    can_edit: bool = Field(alias="canEdit")
    can_view_votes: bool = Field(alias="canViewVotes")
    vote_plus: GetKekV2ArticlesMostReadingResponseArticleRefsNested1125872RelatedDataVotePlus = (
        Field(alias="votePlus")
    )
    vote_minus: GetKekV2ArticlesMostReadingResponseArticleRefsNested1125872RelatedDataVoteMinus = (
        Field(alias="voteMinus")
    )
    draft_reason: Any | None = Field(default=None, alias="draftReason")
    lock_reason: Any | None = Field(default=None, alias="lockReason")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1125872LeadDataImage(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    url: str
    fit: str
    position_y: int = Field(alias="positionY")
    position_x: int = Field(alias="positionX")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1125872LeadData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    text_html: str = Field(alias="textHtml")
    image_url: str = Field(alias="imageUrl")
    button_text_html: str = Field(alias="buttonTextHtml")
    image: GetKekV2ArticlesMostReadingResponseArticleRefsNested1125872LeadDataImage


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1125872FlowNew(BaseModel):
    id: str
    title: str
    alias: str


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1125872Tag(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    title_html: str = Field(alias="titleHtml")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1125872(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    time_published: str = Field(alias="timePublished")
    is_corporative: bool = Field(alias="isCorporative")
    lang: str
    title_html: str = Field(alias="titleHtml")
    editor_version: str = Field(alias="editorVersion")
    post_type: str = Field(alias="postType")
    publication_type: str = Field(alias="publicationType")
    post_labels: list[Any] = Field(alias="postLabels")
    author: GetKekV2ArticlesMostReadingResponseArticleRefsNested1125872Author
    statistics: GetKekV2ArticlesMostReadingResponseArticleRefsNested1125872Statistics
    hubs: list[GetKekV2ArticlesMostReadingResponseArticleRefsNested1125872Hub]
    flows: Any | None = None
    related_data: GetKekV2ArticlesMostReadingResponseArticleRefsNested1125872RelatedData = Field(
        alias="relatedData"
    )
    lead_data: GetKekV2ArticlesMostReadingResponseArticleRefsNested1125872LeadData = Field(
        alias="leadData"
    )
    status: str
    planned_publish_time: Any | None = Field(default=None, alias="plannedPublishTime")
    is_seo: bool = Field(alias="isSeo")
    mode: str
    checked: Any | None = None
    moderation: Any | None = None
    format: str
    reading_time: int = Field(alias="readingTime")
    complexity: str
    is_in_blacklist: Any | None = Field(default=None, alias="isInBlacklist")
    flow_new: GetKekV2ArticlesMostReadingResponseArticleRefsNested1125872FlowNew = Field(
        alias="flowNew"
    )
    tags: list[GetKekV2ArticlesMostReadingResponseArticleRefsNested1125872Tag]


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126140Author(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    fullname: Any | None = None
    avatar_url: str = Field(alias="avatarUrl")
    speciality: str
    deleted: bool
    is_seo: bool = Field(alias="isSeo")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126140Statistics(BaseModel):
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


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126140Hub(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    type: str
    title: str
    title_html: str = Field(alias="titleHtml")
    is_profiled: bool = Field(alias="isProfiled")
    related_data: Any | None = Field(default=None, alias="relatedData")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126140RelatedDataVotePlus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126140RelatedDataVoteMinus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126140RelatedData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    vote: Any | None = None
    unread_comments_count: int = Field(alias="unreadCommentsCount")
    bookmarked: bool
    can_comment: bool = Field(alias="canComment")
    can_edit: bool = Field(alias="canEdit")
    can_view_votes: bool = Field(alias="canViewVotes")
    vote_plus: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126140RelatedDataVotePlus = (
        Field(alias="votePlus")
    )
    vote_minus: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126140RelatedDataVoteMinus = (
        Field(alias="voteMinus")
    )
    draft_reason: Any | None = Field(default=None, alias="draftReason")
    lock_reason: Any | None = Field(default=None, alias="lockReason")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126140LeadDataImage(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    url: str
    fit: str
    position_y: int = Field(alias="positionY")
    position_x: int = Field(alias="positionX")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126140LeadData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    text_html: str = Field(alias="textHtml")
    image_url: str = Field(alias="imageUrl")
    button_text_html: str = Field(alias="buttonTextHtml")
    image: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126140LeadDataImage


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126140FlowNew(BaseModel):
    id: str
    title: str
    alias: str


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126140Tag(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    title_html: str = Field(alias="titleHtml")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126140(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    time_published: str = Field(alias="timePublished")
    is_corporative: bool = Field(alias="isCorporative")
    lang: str
    title_html: str = Field(alias="titleHtml")
    editor_version: str = Field(alias="editorVersion")
    post_type: str = Field(alias="postType")
    publication_type: str = Field(alias="publicationType")
    post_labels: list[Any] = Field(alias="postLabels")
    author: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126140Author
    statistics: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126140Statistics
    hubs: list[GetKekV2ArticlesMostReadingResponseArticleRefsNested1126140Hub]
    flows: Any | None = None
    related_data: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126140RelatedData = Field(
        alias="relatedData"
    )
    lead_data: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126140LeadData = Field(
        alias="leadData"
    )
    status: str
    planned_publish_time: Any | None = Field(default=None, alias="plannedPublishTime")
    is_seo: bool = Field(alias="isSeo")
    mode: str
    checked: Any | None = None
    moderation: Any | None = None
    format: str
    reading_time: int = Field(alias="readingTime")
    complexity: str
    is_in_blacklist: Any | None = Field(default=None, alias="isInBlacklist")
    flow_new: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126140FlowNew = Field(
        alias="flowNew"
    )
    tags: list[GetKekV2ArticlesMostReadingResponseArticleRefsNested1126140Tag]


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126346Author(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    fullname: str
    avatar_url: str = Field(alias="avatarUrl")
    speciality: str
    deleted: bool
    is_seo: bool = Field(alias="isSeo")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126346Statistics(BaseModel):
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


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126346Hub(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    type: str
    title: str
    title_html: str = Field(alias="titleHtml")
    is_profiled: bool = Field(alias="isProfiled")
    related_data: Any | None = Field(default=None, alias="relatedData")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126346RelatedDataVotePlus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126346RelatedDataVoteMinus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126346RelatedData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    vote: Any | None = None
    unread_comments_count: int = Field(alias="unreadCommentsCount")
    bookmarked: bool
    can_comment: bool = Field(alias="canComment")
    can_edit: bool = Field(alias="canEdit")
    can_view_votes: bool = Field(alias="canViewVotes")
    vote_plus: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126346RelatedDataVotePlus = (
        Field(alias="votePlus")
    )
    vote_minus: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126346RelatedDataVoteMinus = (
        Field(alias="voteMinus")
    )
    draft_reason: Any | None = Field(default=None, alias="draftReason")
    lock_reason: Any | None = Field(default=None, alias="lockReason")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126346LeadDataImage(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    url: str
    fit: str
    position_y: int = Field(alias="positionY")
    position_x: int = Field(alias="positionX")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126346LeadData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    text_html: str = Field(alias="textHtml")
    image_url: str = Field(alias="imageUrl")
    button_text_html: str = Field(alias="buttonTextHtml")
    image: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126346LeadDataImage


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126346FlowNew(BaseModel):
    id: str
    title: str
    alias: str


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126346Tag(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    title_html: str = Field(alias="titleHtml")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126346(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    time_published: str = Field(alias="timePublished")
    is_corporative: bool = Field(alias="isCorporative")
    lang: str
    title_html: str = Field(alias="titleHtml")
    editor_version: str = Field(alias="editorVersion")
    post_type: str = Field(alias="postType")
    publication_type: str = Field(alias="publicationType")
    post_labels: list[Any] = Field(alias="postLabels")
    author: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126346Author
    statistics: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126346Statistics
    hubs: list[GetKekV2ArticlesMostReadingResponseArticleRefsNested1126346Hub]
    flows: Any | None = None
    related_data: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126346RelatedData = Field(
        alias="relatedData"
    )
    lead_data: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126346LeadData = Field(
        alias="leadData"
    )
    status: str
    planned_publish_time: Any | None = Field(default=None, alias="plannedPublishTime")
    is_seo: bool = Field(alias="isSeo")
    mode: str
    checked: Any | None = None
    moderation: Any | None = None
    format: str
    reading_time: int = Field(alias="readingTime")
    complexity: Any | None = None
    is_in_blacklist: Any | None = Field(default=None, alias="isInBlacklist")
    flow_new: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126346FlowNew = Field(
        alias="flowNew"
    )
    tags: list[GetKekV2ArticlesMostReadingResponseArticleRefsNested1126346Tag]


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126350Author(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    fullname: str
    avatar_url: Any | None = Field(default=None, alias="avatarUrl")
    speciality: Any | None = None
    deleted: bool
    is_seo: bool = Field(alias="isSeo")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126350Statistics(BaseModel):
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


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126350Hub(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    type: str
    title: str
    title_html: str = Field(alias="titleHtml")
    is_profiled: bool = Field(alias="isProfiled")
    related_data: Any | None = Field(default=None, alias="relatedData")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126350RelatedDataVotePlus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126350RelatedDataVoteMinus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126350RelatedData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    vote: Any | None = None
    unread_comments_count: int = Field(alias="unreadCommentsCount")
    bookmarked: bool
    can_comment: bool = Field(alias="canComment")
    can_edit: bool = Field(alias="canEdit")
    can_view_votes: bool = Field(alias="canViewVotes")
    vote_plus: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126350RelatedDataVotePlus = (
        Field(alias="votePlus")
    )
    vote_minus: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126350RelatedDataVoteMinus = (
        Field(alias="voteMinus")
    )
    draft_reason: Any | None = Field(default=None, alias="draftReason")
    lock_reason: Any | None = Field(default=None, alias="lockReason")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126350LeadDataImage(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    url: str
    fit: str
    position_y: int = Field(alias="positionY")
    position_x: int = Field(alias="positionX")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126350LeadData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    text_html: str = Field(alias="textHtml")
    image_url: str = Field(alias="imageUrl")
    button_text_html: str = Field(alias="buttonTextHtml")
    image: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126350LeadDataImage


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126350FlowNew(BaseModel):
    id: str
    title: str
    alias: str


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126350Tag(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    title_html: str = Field(alias="titleHtml")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126350(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    time_published: str = Field(alias="timePublished")
    is_corporative: bool = Field(alias="isCorporative")
    lang: str
    title_html: str = Field(alias="titleHtml")
    editor_version: str = Field(alias="editorVersion")
    post_type: str = Field(alias="postType")
    publication_type: str = Field(alias="publicationType")
    post_labels: list[Any] = Field(alias="postLabels")
    author: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126350Author
    statistics: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126350Statistics
    hubs: list[GetKekV2ArticlesMostReadingResponseArticleRefsNested1126350Hub]
    flows: Any | None = None
    related_data: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126350RelatedData = Field(
        alias="relatedData"
    )
    lead_data: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126350LeadData = Field(
        alias="leadData"
    )
    status: str
    planned_publish_time: Any | None = Field(default=None, alias="plannedPublishTime")
    is_seo: bool = Field(alias="isSeo")
    mode: str
    checked: Any | None = None
    moderation: Any | None = None
    format: str
    reading_time: int = Field(alias="readingTime")
    complexity: str
    is_in_blacklist: Any | None = Field(default=None, alias="isInBlacklist")
    flow_new: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126350FlowNew = Field(
        alias="flowNew"
    )
    tags: list[GetKekV2ArticlesMostReadingResponseArticleRefsNested1126350Tag]


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126654Author(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    fullname: Any | None = None
    avatar_url: Any | None = Field(default=None, alias="avatarUrl")
    speciality: Any | None = None
    deleted: bool
    is_seo: bool = Field(alias="isSeo")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126654Statistics(BaseModel):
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


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126654Hub(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    type: str
    title: str
    title_html: str = Field(alias="titleHtml")
    is_profiled: bool = Field(alias="isProfiled")
    related_data: Any | None = Field(default=None, alias="relatedData")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126654RelatedDataVotePlus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126654RelatedDataVoteMinus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126654RelatedData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    vote: Any | None = None
    unread_comments_count: int = Field(alias="unreadCommentsCount")
    bookmarked: bool
    can_comment: bool = Field(alias="canComment")
    can_edit: bool = Field(alias="canEdit")
    can_view_votes: bool = Field(alias="canViewVotes")
    vote_plus: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126654RelatedDataVotePlus = (
        Field(alias="votePlus")
    )
    vote_minus: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126654RelatedDataVoteMinus = (
        Field(alias="voteMinus")
    )
    draft_reason: Any | None = Field(default=None, alias="draftReason")
    lock_reason: Any | None = Field(default=None, alias="lockReason")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126654LeadDataImage(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    url: str
    fit: str
    position_y: int = Field(alias="positionY")
    position_x: int = Field(alias="positionX")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126654LeadData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    text_html: str = Field(alias="textHtml")
    image_url: str = Field(alias="imageUrl")
    button_text_html: str = Field(alias="buttonTextHtml")
    image: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126654LeadDataImage


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126654FlowNew(BaseModel):
    id: str
    title: str
    alias: str


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126654Tag(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    title_html: str = Field(alias="titleHtml")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126654(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    time_published: str = Field(alias="timePublished")
    is_corporative: bool = Field(alias="isCorporative")
    lang: str
    title_html: str = Field(alias="titleHtml")
    editor_version: str = Field(alias="editorVersion")
    post_type: str = Field(alias="postType")
    publication_type: str = Field(alias="publicationType")
    post_labels: list[Any] = Field(alias="postLabels")
    author: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126654Author
    statistics: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126654Statistics
    hubs: list[GetKekV2ArticlesMostReadingResponseArticleRefsNested1126654Hub]
    flows: Any | None = None
    related_data: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126654RelatedData = Field(
        alias="relatedData"
    )
    lead_data: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126654LeadData = Field(
        alias="leadData"
    )
    status: str
    planned_publish_time: Any | None = Field(default=None, alias="plannedPublishTime")
    is_seo: bool = Field(alias="isSeo")
    mode: str
    checked: Any | None = None
    moderation: Any | None = None
    format: str
    reading_time: int = Field(alias="readingTime")
    complexity: str
    is_in_blacklist: Any | None = Field(default=None, alias="isInBlacklist")
    flow_new: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126654FlowNew = Field(
        alias="flowNew"
    )
    tags: list[GetKekV2ArticlesMostReadingResponseArticleRefsNested1126654Tag]


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126672Author(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    fullname: str
    avatar_url: str = Field(alias="avatarUrl")
    speciality: str
    deleted: bool
    is_seo: bool = Field(alias="isSeo")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126672Statistics(BaseModel):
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


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126672Hub(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    type: str
    title: str
    title_html: str = Field(alias="titleHtml")
    is_profiled: bool = Field(alias="isProfiled")
    related_data: Any | None = Field(default=None, alias="relatedData")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126672RelatedDataVotePlus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126672RelatedDataVoteMinus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126672RelatedData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    vote: Any | None = None
    unread_comments_count: int = Field(alias="unreadCommentsCount")
    bookmarked: bool
    can_comment: bool = Field(alias="canComment")
    can_edit: bool = Field(alias="canEdit")
    can_view_votes: bool = Field(alias="canViewVotes")
    vote_plus: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126672RelatedDataVotePlus = (
        Field(alias="votePlus")
    )
    vote_minus: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126672RelatedDataVoteMinus = (
        Field(alias="voteMinus")
    )
    draft_reason: Any | None = Field(default=None, alias="draftReason")
    lock_reason: Any | None = Field(default=None, alias="lockReason")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126672LeadDataImage(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    url: str
    fit: str
    position_y: int = Field(alias="positionY")
    position_x: int = Field(alias="positionX")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126672LeadData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    text_html: str = Field(alias="textHtml")
    image_url: str = Field(alias="imageUrl")
    button_text_html: str = Field(alias="buttonTextHtml")
    image: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126672LeadDataImage


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126672FlowNew(BaseModel):
    id: str
    title: str
    alias: str


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126672Tag(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    title_html: str = Field(alias="titleHtml")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126672(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    time_published: str = Field(alias="timePublished")
    is_corporative: bool = Field(alias="isCorporative")
    lang: str
    title_html: str = Field(alias="titleHtml")
    editor_version: str = Field(alias="editorVersion")
    post_type: str = Field(alias="postType")
    publication_type: str = Field(alias="publicationType")
    post_labels: list[Any] = Field(alias="postLabels")
    author: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126672Author
    statistics: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126672Statistics
    hubs: list[GetKekV2ArticlesMostReadingResponseArticleRefsNested1126672Hub]
    flows: Any | None = None
    related_data: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126672RelatedData = Field(
        alias="relatedData"
    )
    lead_data: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126672LeadData = Field(
        alias="leadData"
    )
    status: str
    planned_publish_time: Any | None = Field(default=None, alias="plannedPublishTime")
    is_seo: bool = Field(alias="isSeo")
    mode: str
    checked: Any | None = None
    moderation: Any | None = None
    format: str
    reading_time: int = Field(alias="readingTime")
    complexity: str
    is_in_blacklist: Any | None = Field(default=None, alias="isInBlacklist")
    flow_new: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126672FlowNew = Field(
        alias="flowNew"
    )
    tags: list[GetKekV2ArticlesMostReadingResponseArticleRefsNested1126672Tag]


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126754Author(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    fullname: str
    avatar_url: str = Field(alias="avatarUrl")
    speciality: str
    deleted: bool
    is_seo: bool = Field(alias="isSeo")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126754Statistics(BaseModel):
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


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126754Hub(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    type: str
    title: str
    title_html: str = Field(alias="titleHtml")
    is_profiled: bool = Field(alias="isProfiled")
    related_data: Any | None = Field(default=None, alias="relatedData")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126754RelatedDataVotePlus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126754RelatedDataVoteMinus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126754RelatedData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    vote: Any | None = None
    unread_comments_count: int = Field(alias="unreadCommentsCount")
    bookmarked: bool
    can_comment: bool = Field(alias="canComment")
    can_edit: bool = Field(alias="canEdit")
    can_view_votes: bool = Field(alias="canViewVotes")
    vote_plus: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126754RelatedDataVotePlus = (
        Field(alias="votePlus")
    )
    vote_minus: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126754RelatedDataVoteMinus = (
        Field(alias="voteMinus")
    )
    draft_reason: Any | None = Field(default=None, alias="draftReason")
    lock_reason: Any | None = Field(default=None, alias="lockReason")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126754LeadDataImage(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    url: str
    fit: str
    position_y: int = Field(alias="positionY")
    position_x: int = Field(alias="positionX")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126754LeadData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    text_html: str = Field(alias="textHtml")
    image_url: str = Field(alias="imageUrl")
    button_text_html: str = Field(alias="buttonTextHtml")
    image: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126754LeadDataImage


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126754FlowNew(BaseModel):
    id: str
    title: str
    alias: str


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126754Tag(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    title_html: str = Field(alias="titleHtml")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126754(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    time_published: str = Field(alias="timePublished")
    is_corporative: bool = Field(alias="isCorporative")
    lang: str
    title_html: str = Field(alias="titleHtml")
    editor_version: str = Field(alias="editorVersion")
    post_type: str = Field(alias="postType")
    publication_type: str = Field(alias="publicationType")
    post_labels: list[Any] = Field(alias="postLabels")
    author: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126754Author
    statistics: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126754Statistics
    hubs: list[GetKekV2ArticlesMostReadingResponseArticleRefsNested1126754Hub]
    flows: Any | None = None
    related_data: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126754RelatedData = Field(
        alias="relatedData"
    )
    lead_data: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126754LeadData = Field(
        alias="leadData"
    )
    status: str
    planned_publish_time: Any | None = Field(default=None, alias="plannedPublishTime")
    is_seo: bool = Field(alias="isSeo")
    mode: str
    checked: Any | None = None
    moderation: Any | None = None
    format: str
    reading_time: int = Field(alias="readingTime")
    complexity: str
    is_in_blacklist: Any | None = Field(default=None, alias="isInBlacklist")
    flow_new: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126754FlowNew = Field(
        alias="flowNew"
    )
    tags: list[GetKekV2ArticlesMostReadingResponseArticleRefsNested1126754Tag]


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774PostLabelData(BaseModel):
    url: Any | None = None


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774PostLabel(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    type: str
    type_of: str = Field(alias="typeOf")
    title: str
    data: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774PostLabelData


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774Author(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    fullname: Any | None = None
    avatar_url: Any | None = Field(default=None, alias="avatarUrl")
    speciality: Any | None = None
    deleted: bool
    is_seo: bool = Field(alias="isSeo")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774Statistics(BaseModel):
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


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774Hub(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    type: str
    title: str
    title_html: str = Field(alias="titleHtml")
    is_profiled: bool = Field(alias="isProfiled")
    related_data: Any | None = Field(default=None, alias="relatedData")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774RelatedDataVotePlus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774RelatedDataVoteMinus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774RelatedData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    vote: Any | None = None
    unread_comments_count: int = Field(alias="unreadCommentsCount")
    bookmarked: bool
    can_comment: bool = Field(alias="canComment")
    can_edit: bool = Field(alias="canEdit")
    can_view_votes: bool = Field(alias="canViewVotes")
    vote_plus: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774RelatedDataVotePlus = (
        Field(alias="votePlus")
    )
    vote_minus: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774RelatedDataVoteMinus = (
        Field(alias="voteMinus")
    )
    draft_reason: Any | None = Field(default=None, alias="draftReason")
    lock_reason: Any | None = Field(default=None, alias="lockReason")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774LeadDataImage(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    url: str
    fit: str
    position_y: int = Field(alias="positionY")
    position_x: int = Field(alias="positionX")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774LeadData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    text_html: str = Field(alias="textHtml")
    image_url: str = Field(alias="imageUrl")
    button_text_html: str = Field(alias="buttonTextHtml")
    image: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774LeadDataImage


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774FlowNew(BaseModel):
    id: str
    title: str
    alias: str


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774Tag(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    title_html: str = Field(alias="titleHtml")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    time_published: str = Field(alias="timePublished")
    is_corporative: bool = Field(alias="isCorporative")
    lang: str
    title_html: str = Field(alias="titleHtml")
    editor_version: str = Field(alias="editorVersion")
    post_type: str = Field(alias="postType")
    publication_type: str = Field(alias="publicationType")
    post_labels: list[GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774PostLabel] = Field(
        alias="postLabels"
    )
    author: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774Author
    statistics: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774Statistics
    hubs: list[GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774Hub]
    flows: Any | None = None
    related_data: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774RelatedData = Field(
        alias="relatedData"
    )
    lead_data: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774LeadData = Field(
        alias="leadData"
    )
    status: str
    planned_publish_time: Any | None = Field(default=None, alias="plannedPublishTime")
    is_seo: bool = Field(alias="isSeo")
    mode: str
    checked: Any | None = None
    moderation: Any | None = None
    format: str
    reading_time: int = Field(alias="readingTime")
    complexity: str
    is_in_blacklist: Any | None = Field(default=None, alias="isInBlacklist")
    flow_new: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774FlowNew = Field(
        alias="flowNew"
    )
    tags: list[GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774Tag]


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126782Author(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    fullname: str
    avatar_url: str = Field(alias="avatarUrl")
    speciality: str
    deleted: bool
    is_seo: bool = Field(alias="isSeo")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126782Statistics(BaseModel):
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


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126782Hub(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    type: str
    title: str
    title_html: str = Field(alias="titleHtml")
    is_profiled: bool = Field(alias="isProfiled")
    related_data: Any | None = Field(default=None, alias="relatedData")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126782RelatedDataVotePlus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126782RelatedDataVoteMinus(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    can_vote: bool = Field(alias="canVote")
    is_charge_enough: bool = Field(alias="isChargeEnough")
    is_karma_enough: bool = Field(alias="isKarmaEnough")
    is_voting_over: bool = Field(alias="isVotingOver")
    is_publication_limit_enough: bool = Field(alias="isPublicationLimitEnough")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126782RelatedData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    vote: Any | None = None
    unread_comments_count: int = Field(alias="unreadCommentsCount")
    bookmarked: bool
    can_comment: bool = Field(alias="canComment")
    can_edit: bool = Field(alias="canEdit")
    can_view_votes: bool = Field(alias="canViewVotes")
    vote_plus: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126782RelatedDataVotePlus = (
        Field(alias="votePlus")
    )
    vote_minus: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126782RelatedDataVoteMinus = (
        Field(alias="voteMinus")
    )
    draft_reason: Any | None = Field(default=None, alias="draftReason")
    lock_reason: Any | None = Field(default=None, alias="lockReason")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126782LeadDataImage(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    url: str
    fit: str
    position_y: int = Field(alias="positionY")
    position_x: int = Field(alias="positionX")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126782LeadData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    text_html: str = Field(alias="textHtml")
    image_url: str = Field(alias="imageUrl")
    button_text_html: str = Field(alias="buttonTextHtml")
    image: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126782LeadDataImage


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126782FlowNew(BaseModel):
    id: str
    title: str
    alias: str


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126782Tag(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    title_html: str = Field(alias="titleHtml")


class GetKekV2ArticlesMostReadingResponseArticleRefsNested1126782(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    time_published: str = Field(alias="timePublished")
    is_corporative: bool = Field(alias="isCorporative")
    lang: str
    title_html: str = Field(alias="titleHtml")
    editor_version: str = Field(alias="editorVersion")
    post_type: str = Field(alias="postType")
    publication_type: str = Field(alias="publicationType")
    post_labels: list[Any] = Field(alias="postLabels")
    author: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126782Author
    statistics: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126782Statistics
    hubs: list[GetKekV2ArticlesMostReadingResponseArticleRefsNested1126782Hub]
    flows: Any | None = None
    related_data: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126782RelatedData = Field(
        alias="relatedData"
    )
    lead_data: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126782LeadData = Field(
        alias="leadData"
    )
    status: str
    planned_publish_time: Any | None = Field(default=None, alias="plannedPublishTime")
    is_seo: bool = Field(alias="isSeo")
    mode: str
    checked: Any | None = None
    moderation: Any | None = None
    format: str
    reading_time: int = Field(alias="readingTime")
    complexity: Any | None = None
    is_in_blacklist: Any | None = Field(default=None, alias="isInBlacklist")
    flow_new: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126782FlowNew = Field(
        alias="flowNew"
    )
    tags: list[GetKekV2ArticlesMostReadingResponseArticleRefsNested1126782Tag]


class GetKekV2ArticlesMostReadingResponseArticleRefs(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    field_1098806: GetKekV2ArticlesMostReadingResponseArticleRefsNested1098806 = Field(
        alias="1098806"
    )
    field_1125872: GetKekV2ArticlesMostReadingResponseArticleRefsNested1125872 = Field(
        alias="1125872"
    )
    field_1126140: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126140 = Field(
        alias="1126140"
    )
    field_1126346: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126346 = Field(
        alias="1126346"
    )
    field_1126350: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126350 = Field(
        alias="1126350"
    )
    field_1126654: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126654 = Field(
        alias="1126654"
    )
    field_1126672: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126672 = Field(
        alias="1126672"
    )
    field_1126754: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126754 = Field(
        alias="1126754"
    )
    field_1126774: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126774 = Field(
        alias="1126774"
    )
    field_1126782: GetKekV2ArticlesMostReadingResponseArticleRefsNested1126782 = Field(
        alias="1126782"
    )


class GetKekV2ArticlesMostReadingResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    article_ids: list[str] = Field(alias="articleIds")
    article_refs: GetKekV2ArticlesMostReadingResponseArticleRefs = Field(alias="articleRefs")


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


class GetKekV2HubsResponseHubRefsArtificialIntelligenceStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsArtificialIntelligence(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsArtificialIntelligenceStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsInfosecurityStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsInfosecurity(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsInfosecurityStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsMachineLearningStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsMachineLearning(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsMachineLearningStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsPopularScienceStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsPopularScience(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsPopularScienceStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsDIYStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsDIY(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsDIYStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsProgrammingStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsProgramming(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsProgrammingStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsOpenSourceStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsOpenSource(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsOpenSourceStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsCareerStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsCareer(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsCareerStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsDevManagementStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsDevManagement(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsDevManagementStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsPmStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsPm(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsPmStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsReadStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsRead(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsReadStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsSysAdminStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsSysAdmin(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsSysAdminStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsElectronicsStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsElectronics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsElectronicsStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsItcompaniesStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsItcompanies(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsItcompaniesStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsItInfrastructureStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsItInfrastructure(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsItInfrastructureStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsHistoryStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsHistory(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsHistoryStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsResearchStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsResearch(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsResearchStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsGamesStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsGames(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsGamesStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsEngineeringSystemsStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsEngineeringSystems(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsEngineeringSystemsStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsProductpmStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsProductpm(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsProductpmStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsNetworkTechnologiesStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsNetworkTechnologies(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsNetworkTechnologiesStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsHardwareStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsHardware(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsHardwareStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsWebdevStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsWebdev(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsWebdevStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsHrManagementStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsHrManagement(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsHrManagementStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsGamedevStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsGamedev(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsGamedevStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsLinuxDevStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsLinuxDev(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsLinuxDevStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsPythonStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsPython(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsPythonStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsReverseEngineeringStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsReverseEngineering(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsReverseEngineeringStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsGadgetsStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsGadgets(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsGadgetsStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsAntikvariatStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsAntikvariat(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsAntikvariatStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsFinanceStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsFinance(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsFinanceStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsFuturenowStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsFuturenow(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsFuturenowStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsSAdminStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsSAdmin(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsSAdminStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsAnalysisDesignStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsAnalysisDesign(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsAnalysisDesignStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsControllersStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsControllers(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsControllersStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsContentmarketingStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsContentmarketing(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsContentmarketingStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsDevopsStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsDevops(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsDevopsStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsMathsStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsMaths(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsMathsStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsPhysicsStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsPhysics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsPhysicsStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefsBusinessLawsStatistics(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    subscribers_count: int = Field(alias="subscribersCount")
    rating: float
    authors_count: int = Field(alias="authorsCount")
    posts_count: int = Field(alias="postsCount")
    reach: str


class GetKekV2HubsResponseHubRefsBusinessLaws(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    alias: str
    title_html: str = Field(alias="titleHtml")
    image_url: str = Field(alias="imageUrl")
    description_html: str = Field(alias="descriptionHtml")
    related_data: Any | None = Field(default=None, alias="relatedData")
    statistics: GetKekV2HubsResponseHubRefsBusinessLawsStatistics
    common_tags: list[str] = Field(alias="commonTags")
    is_profiled: bool = Field(alias="isProfiled")
    is_offtop: bool = Field(alias="isOfftop")


class GetKekV2HubsResponseHubRefs(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    artificial_intelligence: GetKekV2HubsResponseHubRefsArtificialIntelligence
    infosecurity: GetKekV2HubsResponseHubRefsInfosecurity
    machine_learning: GetKekV2HubsResponseHubRefsMachineLearning
    popular_science: GetKekV2HubsResponseHubRefsPopularScience
    diy: GetKekV2HubsResponseHubRefsDIY = Field(alias="DIY")
    programming: GetKekV2HubsResponseHubRefsProgramming
    open_source: GetKekV2HubsResponseHubRefsOpenSource
    career: GetKekV2HubsResponseHubRefsCareer
    dev_management: GetKekV2HubsResponseHubRefsDevManagement
    pm: GetKekV2HubsResponseHubRefsPm
    read: GetKekV2HubsResponseHubRefsRead
    sys_admin: GetKekV2HubsResponseHubRefsSysAdmin
    electronics: GetKekV2HubsResponseHubRefsElectronics
    itcompanies: GetKekV2HubsResponseHubRefsItcompanies
    it_infrastructure: GetKekV2HubsResponseHubRefsItInfrastructure = Field(
        alias="it-infrastructure"
    )
    history: GetKekV2HubsResponseHubRefsHistory
    research: GetKekV2HubsResponseHubRefsResearch
    games: GetKekV2HubsResponseHubRefsGames
    engineering_systems: GetKekV2HubsResponseHubRefsEngineeringSystems
    productpm: GetKekV2HubsResponseHubRefsProductpm
    network_technologies: GetKekV2HubsResponseHubRefsNetworkTechnologies
    hardware: GetKekV2HubsResponseHubRefsHardware
    webdev: GetKekV2HubsResponseHubRefsWebdev
    hr_management: GetKekV2HubsResponseHubRefsHrManagement
    gamedev: GetKekV2HubsResponseHubRefsGamedev
    linux_dev: GetKekV2HubsResponseHubRefsLinuxDev
    python: GetKekV2HubsResponseHubRefsPython
    reverse_engineering: GetKekV2HubsResponseHubRefsReverseEngineering = Field(
        alias="reverse-engineering"
    )
    gadgets: GetKekV2HubsResponseHubRefsGadgets
    antikvariat: GetKekV2HubsResponseHubRefsAntikvariat
    finance: GetKekV2HubsResponseHubRefsFinance
    futurenow: GetKekV2HubsResponseHubRefsFuturenow
    s_admin: GetKekV2HubsResponseHubRefsSAdmin
    analysis_design: GetKekV2HubsResponseHubRefsAnalysisDesign
    controllers: GetKekV2HubsResponseHubRefsControllers
    contentmarketing: GetKekV2HubsResponseHubRefsContentmarketing
    devops: GetKekV2HubsResponseHubRefsDevops
    maths: GetKekV2HubsResponseHubRefsMaths
    physics: GetKekV2HubsResponseHubRefsPhysics
    business_laws: GetKekV2HubsResponseHubRefsBusinessLaws = Field(alias="business-laws")


class GetKekV2HubsResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    pages_count: int = Field(alias="pagesCount")
    hub_ids: list[str] = Field(alias="hubIds")
    hub_refs: GetKekV2HubsResponseHubRefs = Field(alias="hubRefs")
