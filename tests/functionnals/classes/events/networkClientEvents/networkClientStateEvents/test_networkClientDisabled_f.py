"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientDisabled
    target = NetworkClientTarget()
