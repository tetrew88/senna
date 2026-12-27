"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientConformityChecked
    target = NetworkClientTarget()
