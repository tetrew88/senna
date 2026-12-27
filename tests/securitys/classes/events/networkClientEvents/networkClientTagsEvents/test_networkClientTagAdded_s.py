"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientTagsEvents.networkClientTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientTagAdded
    target = NetworkClientTarget()
