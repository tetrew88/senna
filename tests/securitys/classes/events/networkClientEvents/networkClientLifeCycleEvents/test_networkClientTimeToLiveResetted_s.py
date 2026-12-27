"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientLifeCycleEvents.networkClientTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientTimeToLiveResetted
    target = NetworkClientTarget()
