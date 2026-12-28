"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessAccessErrors.externalProcessAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessAccessDenied
    target = ExternalProcessTarget()
