"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessTagsErrors.externalProcessTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessTagsError
    target = ExternalProcessTarget()
