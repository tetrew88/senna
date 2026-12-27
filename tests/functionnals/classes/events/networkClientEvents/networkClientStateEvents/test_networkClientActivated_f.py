"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientActivated
    target = NetworkClientTarget()
