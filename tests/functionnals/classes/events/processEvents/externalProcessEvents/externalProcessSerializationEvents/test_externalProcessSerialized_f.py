"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessSerializationEvents.externalProcessSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessSerialized
    target = ExternalProcessTarget()
