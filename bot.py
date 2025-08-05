#!/usr/bin/env python3
import logging
from irc.bot import SingleServerIRCBot
from rivescript import RiveScript

host = "irc.undernet.org"
port = 6667
nick = "frio"
chan = "#ama"

logging.basicConfig(level=logging.DEBUG)

class RiveScriptIRCBot(SingleServerIRCBot):
	def __init__(self, chan, nick, host, port=6667):
		super().__init__([(host, port)], nick, nick)
		self.channel = chan
		self.rs = RiveScript()
		self.rs.load_directory('./brain')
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
				reply = f"{user}: {reply}"
				connection.privmsg(self.channel, reply)

if __name__ == "__main__":
	bot = RiveScriptIRCBot(chan, nick, host, port)
	bot.start()
