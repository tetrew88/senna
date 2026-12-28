"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessStorageEvents.externalProcessRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessRegistered
    target = ExternalProcessTarget()
