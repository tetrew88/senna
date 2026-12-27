"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientLifeCycleEvents.networkClientTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientTimeToLiveUpdated
    target = NetworkClientTarget()
