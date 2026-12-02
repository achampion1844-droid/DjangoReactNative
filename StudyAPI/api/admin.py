from django.contrib import admin
from .models import Assignment, Subject, Subject_Info_Type, Chat, ChatMembership, Message, TextMessage, ConversationMember, Conversation

admin.site.register(Assignment)
admin.site.register(Subject)
admin.site.register(Subject_Info_Type)
admin.site.register(Chat)
admin.site.register(ChatMembership)
admin.site.register(Message)

admin.site.register(Conversation)
admin.site.register(ConversationMember)
admin.site.register(TextMessage)
