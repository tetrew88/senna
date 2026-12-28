"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessMetadataEvents.externalProcessMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessMetadataEvent
    target = ExternalProcessTarget()
