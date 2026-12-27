"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientTagsEvents.networkClientTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientTagRemoved
    target = NetworkClientTarget()
