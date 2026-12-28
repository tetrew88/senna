"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStorageEvents.externalProcessUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessUnregistered
    target = ExternalProcessTarget()
