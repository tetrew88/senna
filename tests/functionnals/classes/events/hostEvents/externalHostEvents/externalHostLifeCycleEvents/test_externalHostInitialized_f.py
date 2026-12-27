"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostInitialized
    target = ExternalHostTarget()
