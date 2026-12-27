"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostAccessEvents.externalHostInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostInspected
    target = ExternalHostTarget()
