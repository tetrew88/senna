"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostAccessEvents.externalHostInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostInspected
    target = ExternalHostTarget()
