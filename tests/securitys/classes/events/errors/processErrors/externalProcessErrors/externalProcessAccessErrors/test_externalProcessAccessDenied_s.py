"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessAccessErrors.externalProcessAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessAccessDenied
    target = ExternalProcessTarget()
