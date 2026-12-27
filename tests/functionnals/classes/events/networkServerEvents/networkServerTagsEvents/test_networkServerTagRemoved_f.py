"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerTagsEvents.networkServerTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerTagRemoved
    target = NetworkServerTarget()
