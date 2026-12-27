"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientTagsEvents.serverClientTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientTagsEvent
    target = ServerClientTarget()
