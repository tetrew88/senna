"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerTagsEvents.networkServerTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerTagAdded
    target = NetworkServerTarget()
