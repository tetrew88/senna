"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientAccessEvents.serverClientAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientAccessEvent
    target = ServerClientTarget()
