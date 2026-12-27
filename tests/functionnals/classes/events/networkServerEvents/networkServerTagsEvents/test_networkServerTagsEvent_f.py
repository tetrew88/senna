"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerTagsEvents.networkServerTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerTagsEvent
    target = NetworkServerTarget()
