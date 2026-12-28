"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessMetadataEvents.externalProcessSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessSourceNameUpdated
    target = ExternalProcessTarget()
