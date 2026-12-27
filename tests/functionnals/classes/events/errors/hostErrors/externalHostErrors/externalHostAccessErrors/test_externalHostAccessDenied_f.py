"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostAccessErrors.externalHostAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostAccessDenied
    target = ExternalHostTarget()
