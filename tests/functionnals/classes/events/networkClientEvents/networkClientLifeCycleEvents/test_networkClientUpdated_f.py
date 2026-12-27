"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientLifeCycleEvents.networkClientUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientUpdated
    target = NetworkClientTarget()
