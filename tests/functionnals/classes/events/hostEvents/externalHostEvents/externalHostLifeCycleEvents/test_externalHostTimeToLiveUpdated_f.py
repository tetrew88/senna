"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostTimeToLiveUpdated
    target = ExternalHostTarget()
