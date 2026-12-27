"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostTimeToLiveResetted
    target = HostTarget()
