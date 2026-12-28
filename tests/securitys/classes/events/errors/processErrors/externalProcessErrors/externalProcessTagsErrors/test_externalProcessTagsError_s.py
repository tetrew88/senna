"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessTagsErrors.externalProcessTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessTagsError
    target = ExternalProcessTarget()
