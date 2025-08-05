#!/usr/bin/env python3
from irc.bot import SingleServerIRCBot
from rivescript import RiveScript

class RiveScriptIRCBot(SingleServerIRCBot):
	def __init__(self, channel, nickname, server, port=6667):
		super().__init__([(server, port)], nickname, nickname)
		self.channel = channel
		self.rs = RiveScript()
		self.rs.load_directory('./brain')  # Folder with your .rive files
		self.rs.sort_replies()

	def on_welcome(self, connection, event):
		connection.join(self.channel)

	def on_pubmsg(self, connection, event):
	    user = event.source.nick
	    message = event.arguments[0]
	    prefix = f"{self.connection.get_nickname()}:"
	    if message.startswith(prefix):
	        user_message = message[len(prefix):].strip()
	        reply = self.rs.reply(user, user_message)
	        if reply:
	            connection.privmsg(self.channel, reply)

if __name__ == "__main__":
	channel = "#ama"
	nickname = "frio"
	server = "irc.undernet.org"
	port = 6667

	bot = RiveScriptIRCBot(channel, nickname, server, port)
	bot.start()
