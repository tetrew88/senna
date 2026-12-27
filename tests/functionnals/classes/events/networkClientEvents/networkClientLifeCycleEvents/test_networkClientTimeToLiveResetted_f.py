"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientLifeCycleEvents.networkClientTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientTimeToLiveResetted
    target = NetworkClientTarget()
