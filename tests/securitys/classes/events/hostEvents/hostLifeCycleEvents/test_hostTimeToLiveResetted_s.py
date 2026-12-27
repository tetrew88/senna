"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostTimeToLiveResetted
    target = HostTarget()
