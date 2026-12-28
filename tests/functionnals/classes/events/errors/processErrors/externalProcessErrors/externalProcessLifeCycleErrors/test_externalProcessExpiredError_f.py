"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.externalProcessExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessExpiredError
    target = ExternalProcessTarget()
