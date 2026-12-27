"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerTagsEvents.networkServerTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerTagsUpdated
    target = NetworkServerTarget()
