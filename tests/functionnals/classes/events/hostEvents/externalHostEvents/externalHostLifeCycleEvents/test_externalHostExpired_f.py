"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostExpired
    target = ExternalHostTarget()
