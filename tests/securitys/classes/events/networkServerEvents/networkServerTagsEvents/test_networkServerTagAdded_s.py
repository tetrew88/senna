"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerTagsEvents.networkServerTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerTagAdded
    target = NetworkServerTarget()
