"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessMetadataEvents.sennaProcessMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessMetadataEvent
    target = SennaProcessTarget()
