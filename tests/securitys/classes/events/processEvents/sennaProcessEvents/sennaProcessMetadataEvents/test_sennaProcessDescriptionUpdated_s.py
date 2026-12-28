"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessMetadataEvents.sennaProcessDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessDescriptionUpdated
    target = SennaProcessTarget()
