"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostSlow import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostSlow_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostSlow

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostSlow
    target = ExternalHostTarget()
