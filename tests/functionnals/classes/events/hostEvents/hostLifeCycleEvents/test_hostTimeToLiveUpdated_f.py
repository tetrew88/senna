"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostTimeToLiveUpdated
    target = HostTarget()
