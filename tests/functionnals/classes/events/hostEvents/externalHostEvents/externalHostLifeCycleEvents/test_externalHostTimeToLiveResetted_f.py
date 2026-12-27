"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostTimeToLiveResetted
    target = ExternalHostTarget()
