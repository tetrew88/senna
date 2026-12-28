"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.failedCheckExternalProcessConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckExternalProcessConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckExternalProcessConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckExternalProcessConformity
    target = ExternalProcessTarget()
