"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessMetadataEvents.externalProcessDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessDescriptionUpdated
    target = ExternalProcessTarget()
