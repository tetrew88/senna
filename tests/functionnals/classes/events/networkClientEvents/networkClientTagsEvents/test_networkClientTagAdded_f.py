"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientTagsEvents.networkClientTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientTagAdded
    target = NetworkClientTarget()
