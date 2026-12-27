"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostTimeToLiveResetted
    target = ExternalHostTarget()
