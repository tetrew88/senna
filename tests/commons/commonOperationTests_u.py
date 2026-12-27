"""core imports"""
from tests.commons.commonTargetEventTests_u import *

"""
    unitary tests of the methods that only some events have, the test class of these events inherit also of one of these classes:

        CommonComparisonTests_u: set_compared_from_instance
        CommonEqualityTests_u: set_compared_from_instance, check_equality
        CommonDiffTests_u: set_compared_from_instance, compare_instances
        CommonChecksumVerifiedTests_u: verify_instance_checksum of an event (isValid)
        CommonInvalidChecksumTests_u: verify_instance_checksum of an error (expectedChecksum, actualChecksum)
        CommonCloneTests_u: set_clone_from_instance
"""

class CommonComparisonTests_u(CommonTargetEventTests_u):
    """
        unitary tests shared by all the comparison events and errors
    """

    def check_refused_comparisons(self, compare):
        """
            method used for check that a comparison method refuse the bad instances, and all the instances when the event is locked
        """
        checksum = self.instance.checksum
        source = self.target.build_source()

        for refusedSource in self.target.get_refused_sources():
            assert compare(source, refusedSource) == False, refusedSource
            assert compare(refusedSource, source) == False, refusedSource

        for name in self.target.corruptedAttributes:
            corruptedSource = self.target.build_source()
            setattr(corruptedSource, name, object())
            assert compare(source, corruptedSource) == False, name
            assert compare(corruptedSource, source) == False, name

        assert self.instance.checksum == checksum

        with mock.patch.object(self.instance, "set_target_from_instance", return_value=False):
            assert compare(source, source) == False
        with mock.patch.object(self.instance, "set_compared_from_instance", return_value=False):
            assert compare(source, source) == False

        self.instance.lock()
        checksum = self.instance.checksum
        assert compare(source, source) == False
        assert self.instance.checksum == checksum


    def build_compared_sources(self):
        """
            method used for create a source, the same source and a different source

                return:
                    tuple
        """
        source = self.target.build_source()
        same = type(source).__init_from_dict__(source.to_dict())
        other = self.target.build_source()
        other.description = "other description"

        return source, same, other


    def test_set_compared_from_instance(self):
        source = MainClass(id=202, className="ComparedSensor", classId=15, classCode=0x150)

        assert self.instance.set_compared_from_instance(source) == True
        assert self.instance.comparedId == 202
        assert self.instance.comparedClassUuid == source.uuid
        assert self.instance.comparedClassName == "ComparedSensor"
        assert self.instance.comparedClassId == 15
        assert self.instance.comparedClassCode == 0x150
        assert self.instance.targetId == self.get_value("targetId")

        checksum = self.instance.checksum
        assert self.instance.set_compared_from_instance("not_a_mainclass") == False
        source._id = "corrupted"
        assert self.instance.set_compared_from_instance(source) == False
        assert self.instance.checksum == checksum

        self.instance.lock()
        assert self.instance.set_compared_from_instance(MainClass(id=203)) == False
        assert self.instance.comparedId == 202


class CommonEqualityTests_u(CommonComparisonTests_u):
    """
        unitary tests shared by all the events which check the equality of two instances
    """

    def test_check_equality(self):
        source, same, other = self.build_compared_sources()

        for compared, isEqual in [(same, True), (other, False)]:
            assert self.instance.check_equality(source, compared) == True
            assert self.instance.isEqual == isEqual
            assert self.instance.targetClassUuid == source.uuid
            assert self.instance.comparedClassUuid == compared.uuid


    def test_check_equality_refusals(self):
        self.check_refused_comparisons(self.instance.check_equality)


class CommonDiffTests_u(CommonComparisonTests_u):
    """
        unitary tests shared by all the events which search the differences between two instances

            hiddenAttributes: names of the attributes whose values must never be written in the event
    """

    hiddenAttributes = ()

    def test_compare_instances(self):
        source, same, other = self.build_compared_sources()

        for compared, isEqual in [(same, True), (other, False)]:
            assert self.instance.compare_instances(source, compared) == True
            assert self.instance.isEqual == isEqual
            awaitedDifferences = source.diff(compared)

            for name in self.hiddenAttributes:
                if name in awaitedDifferences:
                    awaitedDifferences[name] = {"old": "hidden", "new": "hidden"}

            assert self.instance.differences == awaitedDifferences
            assert self.instance.targetClassUuid == source.uuid
            assert self.instance.comparedClassUuid == compared.uuid

        assert self.instance.differences["description"] == {"old": source.description, "new": "other description"}


    def test_compare_instances_refusals(self):
        self.check_refused_comparisons(self.instance.compare_instances)


class CommonChecksumTests_u(CommonTargetEventTests_u):
    """
        unitary tests shared by all the events and errors which verify the checksum of an instance
    """

    def test_verify_instance_checksum_refusals(self):
        checksum = self.instance.checksum

        for refusedSource in self.target.get_refused_sources():
            assert self.instance.verify_instance_checksum(refusedSource, "bad checksum") == False, refusedSource

        assert self.instance.verify_instance_checksum(self.target.build_source(), 123) == False

        for name in self.target.corruptedAttributes:
            corruptedSource = self.target.build_source()
            setattr(corruptedSource, name, object())
            assert self.instance.verify_instance_checksum(corruptedSource, "bad checksum") == False, name

        with mock.patch.object(self.instance, "set_target_from_instance", return_value=False):
            assert self.instance.verify_instance_checksum(self.target.build_source(), "bad checksum") == False

        assert self.instance.checksum == checksum

        self.instance.lock()
        assert self.instance.verify_instance_checksum(self.target.build_source(), "bad checksum") == False


class CommonChecksumVerifiedTests_u(CommonChecksumTests_u):
    """
        unitary tests shared by all the events of a verified checksum
    """

    def test_verify_instance_checksum(self):
        source = self.target.build_source()

        assert self.instance.verify_instance_checksum(source, source.checksum) == True
        assert self.instance.isValid == True
        assert self.instance.targetId == 55
        assert self.instance.targetClassUuid == source.uuid

        # the instance is modified: its checksum is not the same
        trustedChecksum = source.checksum
        source.priority = 3
        assert self.instance.verify_instance_checksum(source, trustedChecksum) == True
        assert self.instance.isValid == False


class CommonInvalidChecksumTests_u(CommonChecksumTests_u):
    """
        unitary tests shared by all the errors of an invalid checksum
    """

    def test_verify_instance_checksum(self):
        source = self.target.build_source()
        trustedChecksum = source.checksum

        # good checksum: there is no error to fill
        assert self.instance.verify_instance_checksum(source, trustedChecksum) == False
        assert self.instance.expectedChecksum == self.get_value("expectedChecksum")
        assert self.instance.targetId == self.get_value("targetId")

        # the instance is modified: its checksum is not the same
        source.priority = 3
        assert self.instance.verify_instance_checksum(source, trustedChecksum) == True
        assert self.instance.expectedChecksum == trustedChecksum
        assert self.instance.actualChecksum == source.checksum
        assert self.instance.targetId == 55
        assert self.instance.targetClassUuid == source.uuid


class CommonCloneTests_u(CommonTargetEventTests_u):
    """
        unitary tests shared by all the events of a cloned instance
    """

    def test_set_clone_from_instance(self):
        source = self.target.build_source()

        assert self.instance.set_clone_from_instance(source) == True
        assert self.instance.cloneId == 55
        assert self.instance.cloneUuid == source.uuid
        assert self.instance.targetId == self.get_value("targetId")

        checksum = self.instance.checksum
        for refusedSource in self.target.get_refused_sources():
            assert self.instance.set_clone_from_instance(refusedSource) == False, refusedSource

        for name in self.target.corruptedAttributes:
            corruptedSource = self.target.build_source()
            setattr(corruptedSource, name, object())
            assert self.instance.set_clone_from_instance(corruptedSource) == False, name
        assert self.instance.checksum == checksum

        self.instance.lock()
        assert self.instance.set_clone_from_instance(self.target.build_source()) == False
