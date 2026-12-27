"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostAccessErrors.externalHostAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostAccessDenied
    target = ExternalHostTarget()
