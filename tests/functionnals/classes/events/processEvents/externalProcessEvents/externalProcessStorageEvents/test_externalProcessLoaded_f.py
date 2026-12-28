"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStorageEvents.externalProcessLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessLoaded
    target = ExternalProcessTarget()
