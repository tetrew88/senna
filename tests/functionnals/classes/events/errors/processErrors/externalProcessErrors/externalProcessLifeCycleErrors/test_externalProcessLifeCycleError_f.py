"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.externalProcessLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessLifeCycleError
    target = ExternalProcessTarget()
