"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientTagsEvents.serverClientTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientTagsEvent
    target = ServerClientTarget()
