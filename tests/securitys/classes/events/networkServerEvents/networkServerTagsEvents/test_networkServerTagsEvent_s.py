"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerTagsEvents.networkServerTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerTagsEvent
    target = NetworkServerTarget()
