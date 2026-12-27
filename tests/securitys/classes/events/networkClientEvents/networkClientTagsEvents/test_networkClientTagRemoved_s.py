"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientTagsEvents.networkClientTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientTagRemoved
    target = NetworkClientTarget()
