"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostTimeToLiveUpdated
    target = ExternalHostTarget()
