"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostCloned
    target = ExternalHostTarget()
