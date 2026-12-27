"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerTagsEvents.networkServerTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerTagRemoved
    target = NetworkServerTarget()
