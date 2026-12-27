"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostTimeToLiveUpdated
    target = HostTarget()
